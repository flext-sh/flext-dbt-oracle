"""Behavioral contract tests for the flext_dbt_oracle public surface.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import pytest
from flext_db_oracle import FlextDbOracleSettings

import flext_dbt_oracle
import tests


class TestsFlextDbtOracleImports:
    """Public-contract behavior for DBT Oracle models, settings, and helpers."""

    @staticmethod
    def test_materialization_enum_members_are_dbt_values() -> None:
        """Test materialization enum members are dbt values."""
        materialization = tests.c.DbtOracle.Dbt.Materialization
        tests.tm.that(
            {member.value for member in materialization},
            eq={"table", "view", "incremental", "snapshot"},
        )

    # NOTE (multi-agent): mro-rn88 — settings dedup: Oracle connection scalars are
    # SSOT in settings.DbOracle.* (inherited); settings.DbtOracle.* holds dbt knobs.
    @staticmethod
    def test_settings_defaults_expose_oracle_connection_contract() -> None:
        """Test settings defaults expose oracle connection contract."""
        settings = flext_dbt_oracle.FlextDbtOracleSettings()
        upstream = FlextDbOracleSettings.DbOracleSettings()

        tests.tm.that(settings.DbOracle.port, eq=upstream.port)
        tests.tm.that(settings.DbOracle.service_name, eq=upstream.service_name)
        tests.tm.that(settings.DbOracle.host, eq=upstream.host)
        tests.tm.that(settings.DbtOracle.schema_name, eq="")

    @staticmethod
    def test_settings_namespace_round_trips_constructor_values() -> None:
        """Test settings namespace round trips constructor values."""
        credential = "topsecret"
        settings = FlextDbOracleSettings(
            DbOracle=FlextDbOracleSettings.DbOracleSettings(
                host="db.example.com",
                password=credential,
                sid="ORCLSID",
            ),
        )
        oracle = flext_dbt_oracle.FlextDbtOracleSettings.model_validate({
            "DbtOracle": {"schema_name": "analytics"},
        }).DbtOracle

        tests.tm.that(settings.DbOracle.host, eq="db.example.com")
        tests.tm.that(settings.DbOracle.password, eq=credential)
        tests.tm.that(settings.DbOracle.sid, eq="ORCLSID")
        tests.tm.that(oracle.schema_name, eq="analytics")

    @staticmethod
    def test_dbt_settings_namespace_exposes_materialization() -> None:
        """Test dbt settings namespace exposes materialization."""
        oracle = flext_dbt_oracle.FlextDbtOracleSettings.model_validate({
            "DbtOracle": {"schema_name": "stg", "materialization": "view"},
        }).DbtOracle

        tests.tm.that(oracle.schema_name, eq="stg")
        tests.tm.that(oracle.materialization, eq="view")

    @staticmethod
    def test_model_defaults_apply_domain_constants() -> None:
        """Test model defaults apply domain constants."""
        model = tests.m.DbtOracle.Model(
            name="orders",
            table_name="stg_orders",
            sql_content="select 1",
        )

        tests.tm.that(model.dbt_model_type, eq=tests.c.DbtOracle.DEFAULT_MODEL_TYPE)
        tests.tm.that(model.schema_name, eq=tests.c.DbtOracle.DEFAULT_SCHEMA_NAME)
        tests.tm.that(model.source_name, eq=tests.c.DbtOracle.DEFAULT_SOURCE_NAME)
        tests.tm.that(
            model.materialization, eq=tests.c.DbtOracle.Dbt.DEFAULT_MATERIALIZATION
        )
        tests.tm.that(model.columns, eq=())
        tests.tm.that(model.dependencies, eq=())

    @staticmethod
    @pytest.mark.parametrize(
        "source_tables",
        [(), ("customers",), ("customers", "orders")],
    )
    def test_generate_staging_models_names_one_model_per_table(
        source_tables: tuple[str, ...],
    ) -> None:
        """Test generate staging models names one model per table."""
        models = tests.u.DbtOracle.ModelBuilder.generate_staging_models(source_tables)

        tests.tm.that(
            [model.name for model in models],
            eq=[f"stg_oracle_{table}" for table in source_tables],
        )
        for table, model in zip(source_tables, models, strict=True):
            tests.tm.that(model.table_name, eq=f"stg_{table}")
            tests.tm.that(model.sql_content, has=f"source('oracle', '{table}')")

    @staticmethod
    def test_oracle_table_adapter_exposes_qualified_relation() -> None:
        """Test oracle table adapter exposes qualified relation."""
        adapter = tests.m.DbtOracle.OracleTableAdapter(
            schema_name="sales",
            table_name="orders",
        )

        tests.tm.that(adapter.relation_name, eq="sales.orders")
        tests.tm.that(
            adapter.model_dump(by_alias=True),
            eq={"schema": "sales", "table": "orders", "relation": "sales.orders"},
        )
