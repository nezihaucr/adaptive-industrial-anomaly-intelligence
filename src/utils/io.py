"""Path, configuration, and result-file helpers.

Planned responsibilities:
- load YAML configuration files;
- create unique experiment directories;
- save metrics and small metadata files.

Status: interface placeholder. No I/O helpers are implemented yet.
"""

from __future__ import annotations

__all__ = ["load_config", "ensure_run_directory", "save_json"]


def load_config(*args, **kwargs):
    """Load an experiment configuration.

    Raises:
        NotImplementedError: Config loading is scheduled for Phase 2.
    """
    raise NotImplementedError("Config loading will be implemented in Phase 2.")


def ensure_run_directory(*args, **kwargs):
    """Create a unique experiment directory.

    Raises:
        NotImplementedError: Run directory creation is scheduled for Phase 2.
    """
    raise NotImplementedError("Run directory creation will be implemented in Phase 2.")


def save_json(*args, **kwargs):
    """Save JSON metadata or metrics.

    Raises:
        NotImplementedError: JSON saving is scheduled for Phase 2.
    """
    raise NotImplementedError("JSON saving will be implemented in Phase 2.")
