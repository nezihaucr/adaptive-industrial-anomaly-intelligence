"""Filesystem-only inspection utilities for MVTec AD.

Status: Phase 1 dataset exploration.

Design rules:
- use only the Python standard library for path discovery and counting;
- never modify files under ``data/raw/``;
- report missing paths, categories, and masks instead of raising;
- keep image decoding and plotting out of this module.
"""

from __future__ import annotations

import importlib.util
import warnings
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence

GOOD = "good"
IMAGE_EXTENSIONS = (".png", ".jpg", ".jpeg")
OPTIONAL_PACKAGES = ("torch", "PIL", "matplotlib", "numpy", "cv2")


@dataclass(frozen=True)
class CategoryLayout:
    """Expected MVTec AD paths for one product category."""

    root: Path
    category: str
    train_good: Path
    test_good: Path
    test_defects: dict[str, Path]
    ground_truth: dict[str, Path]
    issues: tuple[str, ...]


def _as_path(path: str | Path | None) -> Path | None:
    """Expand a user-provided path without touching the filesystem."""
    if path is None:
        return None
    try:
        return Path(path).expanduser()
    except (TypeError, ValueError, OSError) as exc:
        raise ValueError(f"Geçersiz yol değeri: {path!r}") from exc


def resolve_dataset_root(path: str | Path | None = None) -> Path | None:
    """Return a resolved dataset directory, or ``None`` when unavailable."""
    candidate = _as_path(path)
    if candidate is None:
        return None
    try:
        resolved = candidate.resolve(strict=False)
    except (OSError, ValueError, RuntimeError):
        return None
    return resolved if resolved.is_dir() else None


def discover_categories(
    root: str | Path,
    categories: Sequence[str] | None = None,
) -> tuple[list[str], list[str]]:
    """Discover category folders and report any explicitly requested missing ones."""
    dataset_root = _as_path(root)
    found: list[str] = []
    missing: list[str] = []

    if dataset_root is None or not dataset_root.is_dir():
        return found, list(categories or [])

    if categories is None:
        try:
            children = sorted(dataset_root.iterdir(), key=lambda item: item.name)
        except OSError as exc:
            warnings.warn(
                f"Kategori keşfi başarısız: {dataset_root}: {exc}",
                UserWarning,
                stacklevel=2,
            )
            return found, missing

        for child in children:
            if child.is_dir() and (
                (child / "train").is_dir() or (child / "test").is_dir()
            ):
                found.append(child.name)
        return found, missing

    for category in categories:
        candidate = dataset_root / category
        if candidate.is_dir():
            found.append(category)
        else:
            missing.append(category)

    return sorted(found), missing


def inspect_category(root: str | Path, category: str) -> CategoryLayout:
    """Inspect the expected layout of one category without decoding images."""
    dataset_root = _as_path(root) or Path(".")
    category_root = dataset_root / category

    train_good = category_root / "train" / GOOD
    test_root = category_root / "test"
    test_good = test_root / GOOD
    ground_truth_root = category_root / "ground_truth"

    issues: list[str] = []
    if not category_root.is_dir():
        issues.append(f"Kategori klasörü yok: {category_root}")
    if not train_good.is_dir():
        issues.append(f"Eğitim klasörü yok: {train_good}")
    if not test_root.is_dir():
        issues.append(f"Test klasörü yok: {test_root}")
    if not test_good.is_dir():
        issues.append(f"Normal test klasörü yok: {test_good}")
    if not ground_truth_root.is_dir():
        issues.append(f"Maske klasörü yok: {ground_truth_root}")

    test_defects: dict[str, Path] = {}
    if test_root.is_dir():
        try:
            test_children = sorted(test_root.iterdir(), key=lambda item: item.name)
        except OSError as exc:
            issues.append(f"Test klasörü okunamadı: {exc}")
            test_children = []
        for child in test_children:
            if child.is_dir() and child.name != GOOD:
                test_defects[child.name] = child

    ground_truth: dict[str, Path] = {}
    if ground_truth_root.is_dir():
        try:
            gt_children = sorted(
                ground_truth_root.iterdir(), key=lambda item: item.name
            )
        except OSError as exc:
            issues.append(f"Maske klasörü okunamadı: {exc}")
            gt_children = []
        for child in gt_children:
            if child.is_dir():
                ground_truth[child.name] = child

    for defect_type in test_defects:
        if defect_type not in ground_truth:
            issues.append(f"Kusur için maske klasörü yok: {defect_type}")

    return CategoryLayout(
        root=dataset_root,
        category=category,
        train_good=train_good,
        test_good=test_good,
        test_defects=test_defects,
        ground_truth=ground_truth,
        issues=tuple(issues),
    )


def iter_image_files(directory: str | Path) -> list[Path]:
    """Return image files directly inside a directory, sorted by filename."""
    path = _as_path(directory)
    if path is None or not path.is_dir():
        return []
    try:
        children = list(path.iterdir())
    except OSError as exc:
        warnings.warn(
            f"Görüntü klasörü okunamadı: {path}: {exc}",
            UserWarning,
            stacklevel=2,
        )
        return []
    return sorted(
        (
            item
            for item in children
            if item.is_file() and item.suffix.lower() in IMAGE_EXTENSIONS
        ),
        key=lambda item: item.name,
    )


def resolve_mask_path(
    category_root: str | Path,
    defect_type: str,
    image_path: str | Path,
) -> Path | None:
    """Resolve ``<stem>_mask.png`` for a defective image, if it exists."""
    root = _as_path(category_root)
    image = _as_path(image_path)
    if root is None or image is None:
        return None

    mask = root / "ground_truth" / defect_type / f"{image.stem}_mask.png"
    try:
        return mask if mask.is_file() else None
    except OSError:
        return None


def count_category(root: str | Path, category: str) -> dict[str, object]:
    """Count images and masks for one category."""
    layout = inspect_category(root, category)
    category_root = layout.root / layout.category

    defect_counts = {
        defect_type: len(iter_image_files(path))
        for defect_type, path in layout.test_defects.items()
    }
    mask_file_counts = {
        defect_type: len(iter_image_files(path))
        for defect_type, path in layout.ground_truth.items()
    }

    mask_count = 0
    missing_mask_examples: list[str] = []
    for defect_type, path in layout.test_defects.items():
        for image_path in iter_image_files(path):
            mask_path = resolve_mask_path(category_root, defect_type, image_path)
            if mask_path is None:
                if len(missing_mask_examples) < 5:
                    missing_mask_examples.append(str(image_path))
            else:
                mask_count += 1

    issues = list(layout.issues)
    missing_mask_count = sum(defect_counts.values()) - mask_count
    if missing_mask_count > 0:
        issues.append(f"{missing_mask_count} görüntü için maske bulunamadı.")

    return {
        "category": category,
        "train_good": len(iter_image_files(layout.train_good)),
        "test_good": len(iter_image_files(layout.test_good)),
        "defect_counts": defect_counts,
        "anomalous_test": sum(defect_counts.values()),
        "mask_file_counts": mask_file_counts,
        "mask_count": mask_count,
        "missing_masks": missing_mask_count,
        "missing_mask_examples": missing_mask_examples,
        "issues": issues,
    }


def count_all_categories(
    root: str | Path,
    categories: Sequence[str] | None = None,
) -> dict[str, dict[str, object]]:
    """Count images and masks for every discoverable category."""
    found, missing = discover_categories(root, categories)
    if missing:
        warnings.warn(
            f"İstenen kategori(ler) bulunamadı: {', '.join(missing)}",
            UserWarning,
            stacklevel=2,
        )
    return {category: count_category(root, category) for category in found}


def build_manifest(
    root: str | Path,
    categories: Sequence[str] | None = None,
) -> list[dict[str, object]]:
    """Build path/label records without reading image pixels."""
    found, missing = discover_categories(root, categories)
    if missing:
        warnings.warn(
            f"İstenen kategori(ler) bulunamadı: {', '.join(missing)}",
            UserWarning,
            stacklevel=2,
        )

    records: list[dict[str, object]] = []

    for category in found:
        layout = inspect_category(root, category)
        category_root = layout.root / layout.category

        for image_path in iter_image_files(layout.train_good):
            records.append(
                {
                    "dataset": "mvtec_ad",
                    "product_category": category,
                    "split": "train",
                    "defect_type": GOOD,
                    "image_label": "normal",
                    "image_path": image_path,
                    "mask_path": None,
                    "mask_missing": False,
                }
            )

        for image_path in iter_image_files(layout.test_good):
            records.append(
                {
                    "dataset": "mvtec_ad",
                    "product_category": category,
                    "split": "test",
                    "defect_type": GOOD,
                    "image_label": "normal",
                    "image_path": image_path,
                    "mask_path": None,
                    "mask_missing": False,
                }
            )

        for defect_type, path in layout.test_defects.items():
            for image_path in iter_image_files(path):
                mask_path = resolve_mask_path(category_root, defect_type, image_path)
                records.append(
                    {
                        "dataset": "mvtec_ad",
                        "product_category": category,
                        "split": "test",
                        "defect_type": defect_type,
                        "image_label": "anomalous",
                        "image_path": image_path,
                        "mask_path": mask_path,
                        "mask_missing": mask_path is None,
                    }
                )

    return records


def list_defect_examples(
    root: str | Path,
    category: str,
    max_per_defect: int = 1,
) -> dict[str, list[Path]]:
    """Return a few example image paths per defect type."""
    layout = inspect_category(root, category)
    limit = max(0, max_per_defect)
    return {
        defect_type: iter_image_files(path)[:limit]
        for defect_type, path in layout.test_defects.items()
    }


def list_mask_examples(
    root: str | Path,
    category: str,
    max_examples: int = 3,
) -> list[tuple[Path, Path]]:
    """Return matched ``(image, mask)`` paths for visualization."""
    limit = max(0, max_examples)
    if limit == 0:
        return []

    layout = inspect_category(root, category)
    category_root = layout.root / layout.category
    pairs: list[tuple[Path, Path]] = []

    for defect_type, path in layout.test_defects.items():
        for image_path in iter_image_files(path):
            mask_path = resolve_mask_path(category_root, defect_type, image_path)
            if mask_path is None:
                continue
            pairs.append((image_path, mask_path))
            if len(pairs) >= limit:
                return pairs

    return pairs


def optional_dependency_status() -> dict[str, bool]:
    """Report optional package availability without importing the packages."""
    status: dict[str, bool] = {}
    for package in OPTIONAL_PACKAGES:
        try:
            status[package] = importlib.util.find_spec(package) is not None
        except (ImportError, ValueError, AttributeError):
            status[package] = False
    return status


__all__ = [
    "GOOD",
    "IMAGE_EXTENSIONS",
    "OPTIONAL_PACKAGES",
    "CategoryLayout",
    "resolve_dataset_root",
    "discover_categories",
    "inspect_category",
    "iter_image_files",
    "resolve_mask_path",
    "count_category",
    "count_all_categories",
    "build_manifest",
    "list_defect_examples",
    "list_mask_examples",
    "optional_dependency_status",
]
