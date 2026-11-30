# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Dbt Oracle. Models package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_dbt_oracle._models.base import FlextDbtOracleModelsBase
    from flext_dbt_oracle._models.config import FlextDbtOracleModelsConfig
    from flext_dbt_oracle._models.dbt import FlextDbtOracleModelsDbt


__all__: tuple[str, ...] = (
    "FlextDbtOracleModelsBase",
    "FlextDbtOracleModelsConfig",
    "FlextDbtOracleModelsDbt",
)

install_lazy_exports(
    __name__,
    globals(),
    {
        "FlextDbtOracleModelsBase": ".base",
        "FlextDbtOracleModelsConfig": ".config",
        "FlextDbtOracleModelsDbt": ".dbt",
    },
    public_exports=__all__,
    deferred_members=(
        "FlextDbtOracleModelsBase",
        "FlextDbtOracleModelsDbt",
    ),
)
