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


__all__: tuple[str, ...] = (
    "FlextDbtOracleUtilitiesBase",
    "FlextDbtOracleUtilitiesModelBuilder",
)

install_lazy_exports(
    __name__,
    globals(),
    {
        "FlextDbtOracleUtilitiesBase": ".base",
        "FlextDbtOracleUtilitiesModelBuilder": ".model_builder",
    },
    public_exports=__all__,
    deferred_members=(
        "FlextDbtOracleUtilitiesBase",
        "FlextDbtOracleUtilitiesModelBuilder",
    ),
)
