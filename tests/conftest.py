import sys
from pathlib import Path


def _find_repo_root(start: Path) -> Path:
    for candidate in (start, *start.parents):
        if (candidate / "apps" / "api" / "app" / "main.py").exists():
            return candidate
    raise RuntimeError("repo root not found (expected apps/api/app/main.py)")


ROOT = _find_repo_root(Path(__file__).resolve().parent)
sys.path.insert(0, str(ROOT / "apps" / "api"))
sys.path.insert(0, str(ROOT))
