# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Dbt Oracle. Constants package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_dbt_oracle._constants.base import FlextDbtOracleConstantsBase
    from flext_dbt_oracle._constants.enums import FlextDbtOracleConstantsEnums


__all__: tuple[str, ...] = (
    "FlextDbtOracleConstantsBase",
    "FlextDbtOracleConstantsEnums",
)

install_lazy_exports(
    __name__,
    globals(),
    {"FlextDbtOracleConstantsBase": ".base", "FlextDbtOracleConstantsEnums": ".enums"},
    public_exports=__all__,
    deferred_members=("FlextDbtOracleConstantsEnums",),
)
