"""Behavioral tests for FLEXT DBT Oracle settings contract.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import pytest
from flext_db_oracle import FlextDbOracleSettings

import flext_dbt_oracle
import tests


class TestsFlextDbtOracleBasic:
    """Observable public contract for FlextDbtOracle settings."""

    @staticmethod
    def test_dbt_settings_expose_namespaced_scalar_groups() -> None:
        """Dbt settings surface DbOracle connection scalars and DbtOracle knobs."""
        settings = flext_dbt_oracle.FlextDbtOracleSettings()

        tests.tm.that(settings.DbOracle.host, eq="localhost")
        tests.tm.that(settings.DbOracle.service_name, eq="XEPDB1")
        tests.tm.that(settings.DbtOracle.materialization, eq="table")

    @staticmethod
    def test_explicit_schema_name_is_the_target_schema() -> None:
        """An explicit DbtOracle.schema_name is preserved."""
        settings = flext_dbt_oracle.FlextDbtOracleSettings.model_validate({
            "DbtOracle": {"schema_name": "ANALYTICS"},
        })

        tests.tm.that(settings.DbtOracle.schema_name, eq="ANALYTICS")

    @staticmethod
    @pytest.mark.parametrize(("pool_min", "pool_max"), [(1, 10), (5, 5), (2, 3)])
    def test_valid_pool_bounds_are_accepted(pool_min: int, pool_max: int) -> None:
        """pool_max >= pool_min is a valid DbOracle configuration."""
        settings = FlextDbOracleSettings(
            DbOracle=FlextDbOracleSettings.DbOracleSettings(
                pool_min=pool_min,
                pool_max=pool_max,
            ),
        )

        tests.tm.that(settings.DbOracle.pool_min, eq=pool_min)
        tests.tm.that(settings.DbOracle.pool_max, eq=pool_max)

    @staticmethod
    def test_settings_are_idempotent_under_model_dump_roundtrip() -> None:
        """Re-instantiating from model_dump preserves observable dbt state."""
        settings = flext_dbt_oracle.FlextDbtOracleSettings.model_validate({
            "DbtOracle": {"schema_name": "SCHEMA_A", "materialization": "view"},
        })

        rebuilt = flext_dbt_oracle.FlextDbtOracleSettings.model_validate(
            settings.model_dump()
        )

        tests.tm.that(rebuilt.DbtOracle.schema_name, eq=settings.DbtOracle.schema_name)
        tests.tm.that(
            rebuilt.DbtOracle.materialization,
            eq=settings.DbtOracle.materialization,
        )
