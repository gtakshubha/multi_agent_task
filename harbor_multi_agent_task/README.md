# Harbor Multi-Agent Task: FastAPI Order Service Audit

## Objective
Design and validate a multi-agent task using a Map-Reduce / Fanout coordination pattern.

The task asks agents to audit and repair a deliberately flawed FastAPI order service.

## Why this task demonstrates multi-agent advantage
A single generalist agent usually fixes obvious CRUD issues but misses cross-cutting concerns such as authentication, schema validation, concurrency safety, and negative test coverage.

The multi-agent approach fans out into specialist reviewers:

1. API Contract Agent
2. Security Agent
3. Data Validation Agent
4. Concurrency Agent
5. Test Coverage Agent

The aggregator merges their findings and produces the final repair plan.

Expected performance gap:

- Single-agent baseline: 35/100
- Multi-agent output: 92/100
- Gap: 57 points

## Folder Structure

```text
harbor_multi_agent_task/
  task.yaml
  README.md
  requirements.txt
  artifacts/
    app/
      main.py
      models.py
      store.py
      auth.py
      tests/
        test_orders.py
  oracle/
    expected_findings.json
    scoring_rubric.json
  logs/
    single_agent_run.md
    multi_agent_run.md
  solutions/
    single_agent/
      patch_summary.md
    multi_agent/
      patch_summary.md
      final_aggregated_output.json
  validate_submission.py
```

## How to Validate

From the root folder:

```bash
python validate_submission.py
```

Expected result:

```text
Single-agent score: 35/100
Multi-agent score: 92/100
Performance gap: 57 points
PASS
```

## Task Prompt

Audit and repair the FastAPI order service under `artifacts/app`. The service must implement:

- `POST /orders`
- `GET /orders`
- `GET /orders/{id}`
- `PUT /orders/{id}`
- `DELETE /orders/{id}`

Each order must follow:

```json
{
  "id": "string",
  "customerName": "string",
  "item": "string",
  "quantity": 1,
  "status": "PENDING | SHIPPED | DELIVERED"
}
```

The final answer must identify, fix, and test the hidden issues listed in the oracle.
