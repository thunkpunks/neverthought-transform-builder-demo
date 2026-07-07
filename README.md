# neverthought-transform-builder-demo

Local-first demo wrapper for generating claim-bounded transformation records.

This demo wraps the neverthought-governed-admission reference implementation to show how a workflow description can be converted into a claim-bounded transformation record and checked for promotion risks. It does not certify workflows, validate domains, provide compliance authority, perform runtime admissibility, issue receipts, replay decisions, or model deployment readiness.

## What this is

A thin local-first demo UI/CLI for generating synthetic claim-bounded transformation contribution records and validating them through `neverthought-governed-admission`.

## What this is not

Not a commercial service, shop window, billing/auth/tenant system, certification process, compliance authority, legal authority, domain validation, deployment-readiness model, runtime, Gate, admissibility, receipt, replay, E1, Epistemic Wind Tunnel service, or production workflow governance.

## How it relates to neverthought-governed-admission

It depends on the reference implementation for admission discipline. It does not replace or fork the governance engine.

## How it relates to repo-inventory and Tracebench

Those are optional context references only. They are not called as backends.

## How to run

`python scripts/run_demo.py` or `python app/server.py`.

## How to submit a workflow

Use the synthetic-only example fields in `examples/`. Real data is refused/quarantined with `REAL_DATA_OUT_OF_SCOPE_FOR_DEMO`.

## How admission status works

The demo displays the governed-admission result and always states `DOMAIN_INFORMED ≠ DOMAIN_VALIDATED`.

## Non-claims

See `NON_CLAIMS.md`.

## Repo layout

`app/`, `schemas/`, `examples/`, `tests/`, `scripts/`, `reports/`, and `demo_runs/`.
