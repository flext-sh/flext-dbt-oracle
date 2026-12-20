"""FlextDbtOracleConfig — frozen config singleton for flext-dbt-oracle (ADR-005 §7).

Model-less: business rules live in ``config/*.yaml`` under the ``DbtOracle:`` key and
are exposed through the open ``config.DbtOracle`` namespace (``extra="allow"``), with
no per-domain model. Access is ``config.DbtOracle.<domain>[<key>...]``.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import Annotated

from flext_meltano import FlextMeltanoConfig, m


class FlextDbtOracleConfig(FlextMeltanoConfig):
    """DbtOracle config auto-loaded model-less from ``config/*.yaml``."""

    DbtOracle: Annotated[
        m.Meltano.MeltanoNamespace,
        m.Field(
            description=(
                "Open namespace exposing ``config/*.yaml`` under ``DbtOracle``."
            ),
        ),
    ] = m.Meltano.MeltanoNamespace()


config: FlextDbtOracleConfig
"""The process-wide frozen config singleton; resolved on first read."""


def __getattr__(name: str) -> FlextDbtOracleConfig:
    """Resolve the config singleton only when it is read.

    Returns:
        The validated process-wide singleton.

    Raises:
        AttributeError: For any other name.

    """
    if name == "config":
        return FlextDbtOracleConfig.fetch_global()
    raise AttributeError(name)


__all__: list[str] = ["FlextDbtOracleConfig", "config"]
