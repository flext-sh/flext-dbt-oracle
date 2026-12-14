"""Behavioral tests for the Oracle table adapter value object.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

# mypy: warn-unused-ignores=False
# Why: pyrefly flags mutation of frozen Pydantic fields, which mypy does not.

from __future__ import annotations

from collections.abc import Mapping

import flext_infra
import pytest

import tests


class TestsFlextDbtOracleImpl:
    """Public-contract behavior of OracleTableAdapter."""

    @staticmethod
    @pytest.mark.parametrize(
        ("schema_name", "table_name", "expected_relation"),
        [
            ("HR", "EMPLOYEES", "HR.EMPLOYEES"),
            ("SYS", "DUAL", "SYS.DUAL"),
            ("scott", "emp", "scott.emp"),
            ("S", "T", "S.T"),
        ],
    )
    def test_relation_name_is_qualified_schema_dot_table(
        schema_name: str,
        table_name: str,
        expected_relation: str,
    ) -> None:
        """relation_name qualifies the table with its schema."""
        adapter = tests.m.DbtOracle.OracleTableAdapter(
            schema_name=schema_name,
            table_name=table_name,
        )

        tests.tm.that(adapter.relation_name, eq=expected_relation)

    @staticmethod
    def test_public_fields_expose_supplied_values() -> None:
        """The constructor arguments are readable as public fields."""
        adapter = tests.m.DbtOracle.OracleTableAdapter(
            schema_name="HR",
            table_name="EMPLOYEES",
        )

        tests.tm.that(adapter.schema_name, eq="HR")
        tests.tm.that(adapter.table_name, eq="EMPLOYEES")

    @staticmethod
    def test_model_dump_by_alias_returns_full_public_contract() -> None:
        """model_dump(by_alias=True) surfaces schema, table and computed relation."""
        adapter = tests.m.DbtOracle.OracleTableAdapter(
            schema_name="HR",
            table_name="EMPLOYEES",
        )

        tests.tm.that(
            adapter.model_dump(by_alias=True),
            eq={"schema": "HR", "table": "EMPLOYEES", "relation": "HR.EMPLOYEES"},
        )

    @staticmethod
    def test_dumped_relation_matches_relation_name() -> None:
        """model_dump(by_alias=True)['relation'] is consistent with relation_name."""
        adapter = tests.m.DbtOracle.OracleTableAdapter(
            schema_name="FIN", table_name="LEDGER"
        )

        tests.tm.that(
            adapter.model_dump(by_alias=True)["relation"], eq=adapter.relation_name
        )

    @staticmethod
    def test_model_dump_includes_computed_relation_name() -> None:
        """The serialized model carries the computed relation_name."""
        adapter = tests.m.DbtOracle.OracleTableAdapter(
            schema_name="HR", table_name="JOBS"
        )

        tests.tm.that(
            adapter.model_dump(),
            eq={"schema_name": "HR", "table_name": "JOBS", "relation": "HR.JOBS"},
        )

    @staticmethod
    def test_value_equality_by_public_state() -> None:
        """Two adapters with identical fields compare equal."""
        left = tests.m.DbtOracle.OracleTableAdapter(schema_name="HR", table_name="EMP")
        right = tests.m.DbtOracle.OracleTableAdapter(schema_name="HR", table_name="EMP")

        tests.tm.that(left, eq=right)

    @staticmethod
    def test_distinct_state_is_not_equal() -> None:
        """Adapters differing in any field are not equal."""
        base = tests.m.DbtOracle.OracleTableAdapter(schema_name="HR", table_name="EMP")

        tests.tm.that(
            base,
            ne=tests.m.DbtOracle.OracleTableAdapter(
                schema_name="HR", table_name="DEPT"
            ),
        )
        tests.tm.that(
            base,
            ne=tests.m.DbtOracle.OracleTableAdapter(
                schema_name="SYS", table_name="EMP"
            ),
        )

    @staticmethod
    def test_adapter_is_immutable() -> None:
        """Adapter is a frozen value object; mutation is rejected."""
        adapter = tests.m.DbtOracle.OracleTableAdapter(
            schema_name="HR", table_name="EMP"
        )

        tests.tm.rejects_assignment(
            adapter, "schema_name", "SYS", expected=tests.m.ValidationError
        )

    @staticmethod
    @pytest.mark.parametrize(
        "kwargs",
        [{"schema_name": "HR"}, {"table_name": "EMP"}, {}],
    )
    def test_missing_required_field_raises_validation_error(
        kwargs: Mapping[str, str],
    ) -> None:
        """Both schema_name and table_name are mandatory."""
        with flext_infra.FlextInfraTestRunner.nodes.raises(tests.m.ValidationError):
            tests.m.DbtOracle.OracleTableAdapter(**kwargs)
