"""Shared service foundation for flext-dbt-oracle components.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import Annotated, override

from flext_meltano import (
    FlextMeltanoDbtServiceBase as _meltano_FlextMeltanoDbtServiceBase,
)

# NOTE (multi-agent): settings-fallout lane (mro-rn88) — import the module `settings`
# singleton for the strict `from <pkg> import settings` access form
# (was bare/undefined).
import flext_dbt_oracle
from flext_dbt_oracle import FlextDbtOracleSettings, m, p, t


class FlextDbtOracleServiceBase(_meltano_FlextMeltanoDbtServiceBase):
    """Base class for flext-dbt-oracle services."""

    dbt_project_name: Annotated[
        t.NonEmptyStr,
        m.Field(description="Canonical dbt project name for DBT Oracle services"),
    ] = "dbt-oracle"

    @classmethod
    def runtime_bootstrap_options(cls) -> p.RuntimeBootstrapOptions:
        """Return runtime bootstrap options for DBT Oracle services."""
        return m.RuntimeBootstrapOptions(settings_type=FlextDbtOracleSettings)

    @property
    @override
    def settings(self) -> FlextDbtOracleSettings:
        """The typed dbt-oracle settings namespace."""
        return flext_dbt_oracle.settings

    @property
    @override
    def connection_profile(self) -> p.Meltano.DbtConnectionProfile:
        """Dbt connection profile for Oracle-backed workflows."""
        # NOTE (multi-agent): mro-rn88 ADR-006 thin-driver — connection scalars from
        # settings.DbOracle.* (SSOT, no duplication); dbt schema from
        # settings.DbtOracle.
        db = flext_dbt_oracle.settings.DbOracle
        return m.DbtOracle.DbtConnectionProfile(
            host=db.host,
            port=db.port,
            user=db.username,
            password=db.password,
            service_name=db.service_name,
            schema_name=flext_dbt_oracle.settings.DbtOracle.schema_name
            or flext_dbt_oracle.c.DbtOracle.DEFAULT_SCHEMA_NAME,
            project=self.dbt_project_name,
        )


s = FlextDbtOracleServiceBase

__all__: list[str] = ["FlextDbtOracleServiceBase", "s"]
