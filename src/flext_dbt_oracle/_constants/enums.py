"""DBT Oracle constant enumerations and values.

Copyright (c) 2026 FLEXT Team. All rights reserved.
src/flext_dbt_oracle/_constants/enums
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from enum import StrEnum, unique
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from typing import ClassVar


class FlextDbtOracleConstantsEnums:
    """DBT Oracle enumerations and values composed into the constants facade."""

    class Dbt:
        """DBT runtime defaults, metadata, and enums."""

        @unique
        class Materialization(StrEnum):
            """Valid DBT materialization values."""

            TABLE = "table"
            VIEW = "view"
            INCREMENTAL = "incremental"
            SNAPSHOT = "snapshot"

        DEFAULT_MATERIALIZATION: ClassVar[Materialization] = Materialization.VIEW

        # dbt Jinja template, not executable SQL: `source()` is resolved by dbt at
        # compile time against the project's declared sources, so the value never
        # reaches a database driver as a literal.
        STAGING_SELECT_TEMPLATE: ClassVar[str] = (
            "select * from {{{{ source('oracle', '{table}') }}}}"
        )

    DEFAULT_MODEL_TYPE: ClassVar[str] = "staging"
    DEFAULT_SOURCE_NAME: ClassVar[str] = "oracle"
    DEFAULT_SCHEMA_NAME: ClassVar[str] = "public"


__all__: list[str] = ["FlextDbtOracleConstantsEnums"]
