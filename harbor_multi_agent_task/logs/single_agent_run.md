# Single-Agent Baseline Run

## Setup
One general-purpose coding agent was asked to audit and repair the FastAPI order service.

## Observed Behavior
The single agent focused mostly on endpoint CRUD behavior and simple tests.

## Findings Identified

| Finding | Detected | Notes |
|---|---:|---|
| Missing order should return 404 | Yes | Correctly found wrong 400 status. |
| Invalid quantity validation | Partial | Mentioned but did not implement robust constraint. |
| Invalid status validation | No | Missed enum enforcement. |
| DELETE auth requirement | No | Did not identify security issue. |
| Thread-safe store | No | Missed shared mutable state risk. |
| Negative tests | Partial | Added only missing-order test. |

## Score

Single-agent score: **35/100**

## Reason for Weakness
The single-agent run produced a shallow CRUD-focused solution and missed cross-cutting security and concurrency defects. This establishes a weak baseline.
