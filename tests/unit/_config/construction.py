"""Construction and default settings tests for Oracle DBT settings.

Copyright (c) 2026 FLEXT Team. All rights reserved.
tests/unit/_config/construction
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

# NOTE (multi-agent): mro-rn88 — settings dedup: Oracle connection scalars via
# settings.DbOracle.* (inherited); settings.DbtOracle.* holds dbt-only knobs.
from flext_db_oracle import FlextDbOracleSettings

import flext_dbt_oracle
import tests


class TestsFlextDbtOracleConfigConstructionPart:
    """Configuration construction coverage."""

    @staticmethod
    def test_basic_config_creation() -> None:
        """Test creating basic Oracle configuration via DbOracle namespace."""
        settings = flext_dbt_oracle.FlextDbtOracleSettings(
            DbOracle=FlextDbOracleSettings.DbOracleSettings(
                host="localhost",
                username="testuser",
                service_name="XEPDB1",
            ),
        )
        tests.tm.that(settings.DbOracle.host, eq="localhost")
        tests.tm.that(settings.DbOracle.username, eq="testuser")
        tests.tm.that(settings.DbOracle.service_name, eq="XEPDB1")
        tests.tm.that(settings.DbOracle.port, is_=int)
        tests.tm.that(settings.DbOracle.port > 0, truth=True)

    @staticmethod
    def test_config_with_sid() -> None:
        """Test configuration with SID instead of service_name."""
        settings = flext_dbt_oracle.FlextDbtOracleSettings(
            DbOracle=FlextDbOracleSettings.DbOracleSettings(
                host="localhost",
                username="testuser",
                sid="XE",
            ),
        )
        tests.tm.that(settings.DbOracle.host, eq="localhost")
        tests.tm.that(settings.DbOracle.username, eq="testuser")
        tests.tm.that(settings.DbOracle.sid, eq="XE")

    @staticmethod
    def test_config_defaults_when_no_service_name_or_sid() -> None:
        """Test default service name when neither service_name nor sid is provided."""
        settings = flext_dbt_oracle.FlextDbtOracleSettings(
            DbOracle=FlextDbOracleSettings.DbOracleSettings(
                host="localhost",
                username="testuser",
            ),
        )
        tests.tm.that(settings.DbOracle.service_name, none=False)

    @staticmethod
    def test_config_uses_default_constants() -> None:
        """Use the upstream Oracle namespace and declared dbt materializations."""
        settings = flext_dbt_oracle.FlextDbtOracleSettings()
        db = tests.tm.instance(
            settings.DbOracle, FlextDbOracleSettings.DbOracleSettings
        )
        tests.tm.that(db.port, is_=int)
        tests.tm.that(db.port > 0, truth=True)
        tests.tm.that(
            settings.DbtOracle.materialization in tests.c.DbtOracle.Dbt.Materialization,
            truth=True,
        )
        tests.tm.that(db.pool_min, is_=int)
        tests.tm.that(db.pool_max, is_=int)
