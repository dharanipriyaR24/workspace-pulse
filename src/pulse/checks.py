"""Pure check functions (no CLI imports) for tests and Actions."""

from __future__ import annotations

import os
import platform
import sys
from dataclasses import dataclass


@dataclass(frozen=True)
class PulseResult:
    ok: bool
    python_version: str
    platform_system: str
    detail: str


def run_checks() -> PulseResult:
    """Run built-in checks. Extend this module as your workspace grows."""
    py = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    plat = platform.system()
    # Example invariant: require Python 3.10+ in CI-friendly projects
    if sys.version_info < (3, 10):
        return PulseResult(
            ok=False,
            python_version=py,
            platform_system=plat,
            detail="Python 3.10+ required",
        )
    return PulseResult(
        ok=True,
        python_version=py,
        platform_system=plat,
        detail="All checks passed",
    )


def optional_env_hint() -> str | None:
    """Return a hint if a common env file is missing (informational only)."""
    if os.environ.get("CI"):
        return None
    if not os.path.isfile(".env") and os.path.isdir(".git"):
        return "No .env file (optional for local secrets)"
    return None
