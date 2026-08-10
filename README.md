# VeloServe AI Workspace

CrewAI workspace for coordinating work across the VeloServe product family:

- `veloserve` - web server engine
- `velopanel` - hosting control panel
- `platform` - customer SaaS and billing platform
- `licensing` - licensing service
- `community` - community website

## Layout

- `crews/` - crew definitions and shared runner code
- `knowledge/` - shared product, repo, and routing context
- `reports/` - generated crew outputs, created on demand
- `runbooks/` - operating rules for AI execution
- `scripts/` - local launchers, inventory helpers, and QA utilities
- `src/` - AMP entrypoint package and shared input normalization

Operator-local checkout mirrors can live under `repos/` if you want a single workspace for
related VeloServe repositories, but that directory is not required for basic local crew runs and
is not expected to be committed.

If you do want repo-aware prompts and inventory generation, either create local mirrors under
`repos/` or point the helpers at another checkout root with environment overrides such as
`VELOSERVE_AI_REPOS_DIR`.

## Local Setup

From the repo root:

```bash
uv sync --locked --python 3.11
```

This creates the local `.venv` and installs the pinned dependencies used by the README examples
below.

## Current Crew Set

- `product_orchestrator_crew`
- `veloserve_server_crew`
- `velopanel_crew`
- `platform_crew`
- `licensing_crew`
- `community_crew`
- `shared_qa_security_crew`
- `veloserve_product_crew` - legacy roadmap crew kept for compatibility

## Running A Crew

From the workspace root:

```bash
uv run python crews/platform_crew/crew.py
```

Each crew writes a markdown report into `reports/`.

## Local Launcher

Use the local launcher to run any crew with a task-oriented prompt:

```bash
uv run python scripts/run_crew.py platform \
  --goal "Review the next billing improvements for platform.veloserve.io" \
  --repo-scope "platform" \
  --constraints "No production deploys; keep work PR-sized" \
  --success-definition "Return an implementation plan and risks"
```

The launcher also supports the newer structured AMP-style schema:

```bash
uv run python scripts/run_crew.py platform \
  --task-type review_segment \
  --repo-scope platform \
  --segment billing \
  --target platform.veloserve.io \
  --constraints "No production deploys; PR-sized only; no schema-breaking changes" \
  --success-definition "Return prioritized findings, a staging verification checklist, and 3 PR-sized improvement candidates with risks" \
  --artifacts-required findings_list,priority_order,staging_checklist,pr_candidates,risk_summary
```

Another example for VeloPanel:

```bash
uv run python scripts/run_crew.py panel \
  --goal "Add quota enforcement for account-level domain and database creation" \
  --repo-scope "velopanel" \
  --constraints "No destructive account changes; verify ownership and quota checks" \
  --success-definition "Return first PR scope, likely files, and validation steps"
```

## Preset Profiles

Common review profiles are available for `platform` and `panel`.

Examples:

```bash
uv run python scripts/run_crew.py platform --preset billing-review
uv run python scripts/run_crew.py platform --preset auth-review
uv run python scripts/run_crew.py platform --preset billing-structured
uv run python scripts/run_crew.py platform --preset webhooks-hardening
uv run python scripts/run_crew.py platform --preset observability-issue
uv run python scripts/run_crew.py panel --preset quota-review
uv run python scripts/run_crew.py panel --preset ownership-audit
uv run python scripts/run_crew.py panel --preset ownership-hardening-issue
uv run python scripts/run_crew.py panel --preset packages-flow-plan
uv run python scripts/run_crew.py panel --preset account-limits-enforcement
```

You can still override any preset field:

```bash
uv run python scripts/run_crew.py panel \
  --preset quota-review \
  --goal "Review quota enforcement specifically for addon domains and database creation"
```

## CrewAI AMP

This repo now includes an AMP-ready CrewAI project under `src/veloserve_ai_amp/`.

### What It Gives You

- A standard `pyproject.toml` expected by CrewAI AMP
- A deployable entrypoint at `src/veloserve_ai_amp/main.py`
- A generic intake/planning/review crew for assigning VeloServe tasks from the AMP dashboard

### Prepare Environment

Copy `.env.example` to `.env` and set the LLM provider variables you actually use.
For the default OpenAI-backed flow, `OPENAI_API_KEY` must be present before crew execution.

### Local Test

```bash
PYTHONPATH=src \
VELOSERVE_AI_INPUTS_JSON='{"task_type":"review_segment","repo_scope":"platform","segment":"billing","target":"platform.veloserve.io","artifacts_required":["findings_list","staging_checklist","pr_candidates"]}' \
  uv run python -m veloserve_ai_amp.main
```

The module entrypoint now prints the final crew output, so this command works as a real local smoke test.

### AMP Input Schema v1

Recommended payload fields for AMP:

- `task_type`: `review_segment | draft_issue | implementation_plan | hardening_review`
- `repo_scope`: `platform | velopanel | veloserve | licensing | community | admin | api | worker | fullstack`
- `segment`: `billing | auth | notifications | webhooks | infra | observability | support_admin | general`
- `target`: app, flow, or product surface under review
- `constraints`: guardrails for this run
- `success_definition`: what the output must contain
- `artifacts_required`: array or comma-separated artifact list
- `context_urls`: optional array of staging/spec/issue links
- `notes`: optional short context

Legacy `goal` payloads still work. The AMP wrapper now synthesizes a routing goal automatically when you send the structured schema above.

### Deploy To AMP

From the repo root:

```bash
uv run crewai login
uv run crewai deploy validate
uv run crewai deploy create
uv run crewai deploy push
uv run crewai deploy status
uv run crewai deploy logs
```

AMP deployment notes:

- The project must stay in standard CrewAI format with `pyproject.toml`
- `uv.lock` should be committed for reliable deployments
- Put `veloserve-ai` in its own Git repository before the first AMP deployment
- The AMP dashboard will expose run history, traces, metrics, and manual task triggering
