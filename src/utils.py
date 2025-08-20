# src/utils.py
from pathlib import Path
import matplotlib.pyplot as plt
import yaml

def get_project_root() -> Path:
    """
    Resolve the project root:
    - If running from /notebooks, return its parent.
    - Otherwise return current working directory.
    """
    cwd = Path.cwd()
    return cwd.parents[0] if cwd.name == "notebooks" else cwd

def load_config(project_root: Path | None = None, config_rel_path: str = "config/config.yaml"):
    """
    Load YAML config and build common paths.

    Returns
    -------
    cfg : dict
        Parsed YAML config.
    paths : dict[str, Path]
        Dict with PROJECT_ROOT, RAW_PATH, FIG_DIR, INTERIM_D, PROCESSED_D
    """
    pr = Path(project_root) if project_root else get_project_root()
    cfg_path = pr / config_rel_path

    with open(cfg_path, "r", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)

    paths = {
        "PROJECT_ROOT": pr,
        "RAW_PATH":     pr / cfg["raw_data"],
        "FIG_DIR":      pr / cfg["figures"],
        "INTERIM_D":    pr / cfg["interim_data"],
        "PROCESSED_D":  pr / cfg["processed_data"],
    }
    return cfg, paths

def ensure_dirs(paths: dict, keys=("FIG_DIR", "INTERIM_D", "PROCESSED_D")):
    """Create required directories if they don't exist."""
    for k in keys:
        Path(paths[k]).mkdir(parents=True, exist_ok=True)

def savefig(fig_dir, name, dpi=200):
    """
    Save current Matplotlib figure into fig_dir/name.
    """
    fig_dir = Path(fig_dir)
    fig_dir.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(fig_dir / name, dpi=dpi, bbox_inches="tight")
    plt.show()
