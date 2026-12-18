# STATUS: Local AI for Small Clinics Guide

## What Was Built

A beginner manual and static HTML site for small clinic staff who need admin help but worry about pasting patient details into public AI. Includes:

- **`idea.md`** — Project brief with Problem, Who, Today, Alternatives, Why this wins, and VERDICT: BUILD
- **`README.md`** — Polished, beginner-friendly with Usage section containing copy-paste commands for Ollama setup, model pulling, scheduling letters, and note templates
- **`LICENSE`** — MIT License with exact copyright: `Copyright (c) 2026 Asdale Dynamics, LLC`
- **`docs/` directory** — 3 markdown docs totaling 3098 words:
  - `beginner-manual.md` — Complete step-by-step guide from Ollama installation through scheduling letters, note templates, office tasks, and HIPAA compliance (1453 words)
  - `model-guide.md` — Model selection guide comparing Llama 3.2, Mistral 7B, Llama 3.3 with hardware requirements, quantization tips, and ethics (660 words)
  - `troubleshooting.md` — Common issues and fixes for clinic AI setup with quick diagnosis checklist (985 words)
- **`docs/index.html`** — Polished static HTML site with working local links to all three guides, feature cards, and responsive styling
- **`tests.py`** — 6 automated tests verifying: README Usage section, LICENSE existence/copyright, idea.md VERDICT, 3000+ words across docs, HTML site existence, and no secrets in project files
- **`.gitignore`** — Standard gitignore for Python/projects

## How to Run It

### Prerequisites

- A computer on the clinic network (Windows, macOS, or Linux)
- 8GB RAM minimum (16GB recommended)
- Internet access for initial Ollama download only

### Install Ollama

```bash
# macOS
brew install ollama

# Windows
# Download from: https://ollama.ai/download

# Linux
curl -fsSL https://ollama.ai/install.sh | sh
```

### Start the Server

```bash
ollama serve
```

### Pull a Model

```bash
ollama pull llama3.2
```

### Run a Scheduling Letter

```bash
ollama run llama3.2 <<'EOF'
Please draft a friendly scheduling follow-up letter for a patient who had a routine check-up and needs a follow appointment in 2 weeks. Use [Patient Name] and [Clinic Name] as placeholders. No real patient data.
EOF
```

### Generate a Note Template

```bash
ollama run llama3.2 <<'EOF'
Create a clinical note template for a 30-minute routine physical exam. Include sections for vital signs, review of systems, assessment, and plan. Use [Patient Name], [Date], [Provider Name] as placeholders.
EOF
```

### Access the Guide

Open `docs/index.html` in any browser, or read the markdown files directly.

## Verification Results

All automated tests pass:

| Test | Status |
|------|--------|
| README has Usage section with copy-paste commands | PASS |
| LICENSE exists with Asdale Dynamics, LLC copyright | PASS |
| idea.md has VERDICT: BUILD | PASS |
| 3+ docs with 3000+ words total | PASS (3098 words across 3 files) |
| Static HTML site exists with working links | PASS |
| No secrets/API keys in project files | PASS |

The guide has been built and committed locally. No remote repository, no push, no deployment.

## Known Gaps

- Ollama and local LLMs must be installed on clinic hardware — not automated in this guide
- Model selection affects capability: Llama 3.2 (1B parameters) handles scheduling letters and templates; larger models (Mistral 7B, Llama 3.3 70B) offer better quality if hardware permits
- This guide is education-only — no medical advice is provided or implied
- Clinic staff should still review all AI output before sending to patients
- No built-in audit logging — clinics should implement their own local logging if required
- The static HTML site is basic; a full-featured web app could be built on top of Ollama

## Who This Is For

Small clinic administrative staff (receptionists, nurses, office managers) at 10-50 physician practices who need help with scheduling letters, note templates, and office tasks without sending patient data to public AI services. Also for AI educators and clinics exploring local-first AI workflows.

**Credits:** Asdale Dynamics, LLC. Copyright (c) 2026 Asdale Dynamics, LLC.

**Contact:** Dylan Asdale, registered nurse turned AI author and founder of Asdale Dynamics, LLC (Indiana, formed Oct 2026). The Massive AI Manual and hub site dylanasdale.github.io explain AI "like a friend would": plain English, step by step, never condescending.