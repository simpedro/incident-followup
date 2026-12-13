<!-- SIMPLY ENGINEERED / PROJECT 03 -->
<p align="center"><img src="assets/banner.svg" width="100%" alt="Never lose the signal. Escalation logic keeps unacknowledged incidents visible."></p>

# incident-followup

**Python 3.10+ · OPERATIONAL INTELLIGENCE · Educational portfolio prototype**

[Simply Engineered](https://github.com/simpedro) · [Source](app.py) · [Tests](test_app.py) · [CI](.github/workflows/tests.yml)

Models acknowledgment, closure, priority and escalation without duplicate events. In-memory prototype; persistent idempotency, OCR and real notifications are not implemented.

<p align="center"><img src="assets/flow.svg" width="100%" alt="A high-priority incident is evaluated after 20 minutes, beyond its 15-minute deadline."></p>

## How it works

| Stage | Implementation |
| --- | --- |
| **01 · Create** | Priority + timestamp |
| **02 · Evaluate** | Check deadline |
| **03 · Escalate** | One event per instance |

## Architecture

<p align="center"><img src="assets/architecture.svg" width="100%" alt="Create → Evaluate → Escalate; In-memory state · UTC timestamps"></p>

## Run the demo

Python 3.10 or later; no third-party dependencies.

```bash
git clone https://github.com/simpedro/incident-followup.git
cd incident-followup
python app.py
python -m unittest -v
```

**Expected behavior:** A high-priority incident is evaluated after 20 minutes, beyond its 15-minute deadline.

## Repository structure

- `app.py` — Implementation and sample scenario
- `test_app.py` — Regression tests
- `assets/` — Original animated SVG illustrations
- `.github/workflows/` — Continuous integration

## Scope and privacy

An educational portfolio prototype inspired by common operational automation challenges. All examples are fictional and the implementation is newly written; this is not a production system or a copy of employer-owned software. No corporate data, endpoints, credentials, internal names or production source code are included. Visuals illustrate the local sample; they are not live dashboards.

---

<p align="center"><strong>simpedro.</strong> · Made with curiosity. Built with purpose.<br><sub>SIMPLY ENGINEERED / 03</sub></p>
