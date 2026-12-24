# AGENTS.md — flext-dbt-oracle

Law: `~/.agents/rules/law.md`. Workspace contract: the branch-matched
[FLEXT root](https://github.com/flext-sh/flext/blob/0.12.0-dev/AGENTS.md)
(`../AGENTS.md` inside the workspace). This file holds only this package's facts.

**Package:** `flext_dbt_oracle` · deps: `flext-core`, `flext-db-oracle`, `flext-meltano`

## Overview

dbt models for Oracle Database. Thin driver over `flext-meltano` dbt runner (ADR-006).

## Structure

```text
src/flext_dbt_oracle/
├── api.py            # FlextDbtOracle public facade over the service base
├── base.py           # FlextDbtOracleServiceBase (.connection_profile)
├── models.py         # DbtOracle.DbtConnectionProfile, Model, OracleTableAdapter
├── cli.py            # console script → inherited dbt cli_main
├── constants.py typings.py protocols.py utilities.py   # AUTO-GENERATED facets
└── _config.py _settings.py
```

## Code Map

| Symbol                      | Kind  | Location    | Role                                     |
| --------------------------- | ----- | ----------- | ---------------------------------------- |
| `FlextDbtOracle`            | class | `api.py`    | public facade over the service base      |
| `FlextDbtOracleServiceBase` | class | `base.py`   | service base; `connection_profile` entry |
| `DbtConnectionProfile`      | model | `models.py` | typed `m.DbtOracle.*` profile            |

## Conventions (specific to this package)

- `api.py` exposes `FlextDbtOracle` as a thin facade over
  `FlextDbtOracleServiceBase`. Connection profile is a typed `m.DbtOracle.*` model.
- DB access via `flext-db-oracle` (`settings.DbOracle.*`).
- Config/settings canonical pattern: ADR-005 (SSOT) and ADR-024 (DI config contract).
- Codemod governance (ast-grep + make mod): ADR-014.

## Anti-Patterns / Gotchas

- Never declare an Oracle connection model or connection defaults here; the SSOT is
  `settings.DbOracle.*` from `flext-db-oracle` (ADR-006 rule 2).

## Commands

```bash
make check
make test # tests/unit
```
