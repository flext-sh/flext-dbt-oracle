# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Dbt Oracle. Protocols package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_dbt_oracle._protocols.base import FlextDbtOracleProtocolsBase
    from flext_dbt_oracle._protocols.dbt import FlextDbtOracleProtocolsDbt


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "FlextDbtOracleProtocolsBase": ".base",
    "FlextDbtOracleProtocolsDbt": ".dbt",
}
__all__ = ("FlextDbtOracleProtocolsBase", "FlextDbtOracleProtocolsDbt")

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
