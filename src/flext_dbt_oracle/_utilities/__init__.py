# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Dbt Oracle. Utilities package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_dbt_oracle._utilities.base import FlextDbtOracleUtilitiesBase
    from flext_dbt_oracle._utilities.model_builder import (
        FlextDbtOracleUtilitiesModelBuilder,
    )


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "FlextDbtOracleUtilitiesBase": ".base",
    "FlextDbtOracleUtilitiesModelBuilder": ".model_builder",
}
__all__ = ("FlextDbtOracleUtilitiesBase", "FlextDbtOracleUtilitiesModelBuilder")

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
