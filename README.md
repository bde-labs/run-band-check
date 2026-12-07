# run-band-check

Tell an agent task that passes every time from one that passed once, using only the run logs you already saved.

[![Checks](https://github.com/bde-labs/run-band-check/actions/workflows/checks.yml/badge.svg)](https://github.com/bde-labs/run-band-check/actions/workflows/checks.yml) ![Python 3.9+](https://img.shields.io/badge/python-3.9%2B-blue) ![Zero Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen) ![MIT License](https://img.shields.io/badge/license-MIT-green)

## Quickstart

```sh
# Run once without installing
uvx --from git+https://github.com/bde-labs/run-band-check run-band-check LOG

# Or install the command
pipx install git+https://github.com/bde-labs/run-band-check

# Or run from a clone
git clone https://github.com/bde-labs/run-band-check.git && cd run-band-check
python3 -B -m run_band_check samples/clean.jsonl
bash check    # unit tests plus the sample runs
```

A clean sample (exit 0):

```console
$ python3 -B -m run_band_check samples/clean.jsonl
t-alpha: stable-pass 5/5 infra=0
t-bravo: stable-fail 0/5 infra=0
summary: 2 tasks; stable-pass=1 stable-fail=1 varied=0 insufficient-runs=0 mixed-config=0; mean single-run pass rate 50.0%; all-valid-runs-passed 50.0%
```

A sample with findings (exit 1):

```console
$ python3 -B -m run_band_check samples/messy.jsonl
t-alpha: stable-pass 5/5 infra=1
t-bravo: varied 3/5 infra=0
t-charlie: insufficient-runs 3/3 infra=0
t-delta: mixed-config differing=["time_limit_s"] infra=0
t-echo: stable-fail 0/5 infra=0
summary: 5 tasks; stable-pass=1 stable-fail=1 varied=1 insufficient-runs=1 mixed-config=1; mean single-run pass rate 61.1%; all-valid-runs-passed 50.0%
```

## Details

Check saved agent-task runs offline. This tool reads logs; it never runs agents.
From this directory, run:

```sh
python3 -B -m run_band_check [--min-runs N] samples/clean.jsonl
```

The samples are synthetic only. The tool uses pass/fail only. The Trust Layer paper's partial-score `crossed` rule was not read and is not implemented. The default of 5 runs follows that paper and is a choice, not a standard.

Configurations are compared across valid runs only, using top-level keys and canonical JSON values. For example, `600` and `600.0` differ. There are no statistics or confidence intervals. A thin or varied result says nothing about whether a pass was earned.

Configuration fractional numbers that overflow, underflow, or lose decimal digits when converted to a float are rejected. This prevents different configurations from collapsing to the same value.

Exit 0 means all tasks are stable-pass or stable-fail; stable-fail does not set exit 1. Exit 1 means at least one task is varied, insufficient-runs, or mixed-config. Exit 2 means an input or command-line error.

## Contributing

Bug reports and false-positive or false-negative cases are welcome. Open an issue at https://github.com/bde-labs/run-band-check/issues. For questions and ideas, use https://github.com/bde-labs/run-band-check/discussions. Please use synthetic samples only.
