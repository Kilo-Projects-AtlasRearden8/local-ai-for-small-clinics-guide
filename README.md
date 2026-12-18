# Local AI for Small Clinics Guide

> **A beginner-friendly manual for clinic staff who need admin help but worry about pasting patient details into public AI.**

Run AI entirely offline with Ollama — step-by-step instructions for scheduling letters, note templates, and office tasks. Zero data leaves your clinic. No API keys. No subscriptions. Just free, local AI you control.

---

## 🚀 Quick Start (Copy-Paste Commands)

### Usage

```bash
# 1. Install Ollama
brew install ollama              # macOS
# Download from https://ollama.ai/download  # Windows
curl -fsSL https://ollama.ai/install.sh | sh  # Linux

# 2. Start the server
ollama serve

# 3. Pull a model (runs on 8GB RAM)
ollama pull llama3.2

# 4. Generate a scheduling letter
ollama run llama3.2 <<'EOF'
Please draft a friendly scheduling follow-up letter. Use [Patient Name] and [Clinic Name] as placeholders. No real patient data.
EOF

# 5. Create a clinical note template
ollama run llama3.2 <<'EOF'
Create a clinical note template for a 30-minute routine physical exam. Include: vital signs, review of systems, assessment, plan. Use [Patient Name], [Date], [Provider Name] as placeholders.
EOF
```

---

## 📚 Documentation

| Guide | Description |
|-------|-------------|
| [Beginner Manual](docs/beginner-manual.md) | Complete step-by-step: install Ollama, pull models, generate letters, create templates, handle office tasks, HIPAA compliance |
| [Model Selection Guide](docs/model-guide.md) | Compare Llama 3.2, Mistral 7B, Llama 3.3 — hardware requirements, quantization, ethics |
| [Troubleshooting Guide](docs/troubleshooting.md) | Fix: model won't start, slow generation, errors, permissions, network setups, maintenance |

**Or browse the [static HTML site](docs/index.html) in any browser.**

---

## Why Local AI for Clinics?

Small clinics face a unique problem: they need the productivity boost of AI, but **cannot risk sending patient information to services like ChatGPT or Claude**. A single accidental paste of a patient name or diagnosis into a public prompt can result in HIPAA violations costing $50,000+ per incident.

This guide shows you how to run AI **entirely on your own hardware** with Ollama and open-source LLMs:

- ✅ **Zero data leaves the clinic** — all processing stays on-premises
- ✅ **Free open-source models** — no subscriptions, no API keys
- ✅ **Deployable on a $50 Raspberry Pi** — or your existing clinic server
- ✅ **Full HIPAA compliance by design** — no data ever leaves the building
- ✅ **Staff trained in 30 minutes** — no AI expertise required

---

## What You Can Do

### 📋 Scheduling Letters
Generate follow-up letters, appointment reminders, cancellation notices, and referral notes — all with placeholder tags like `[Patient Name]` and `[Clinic Name]`.

### 🩺 Note Templates
Create clinical note structures for physical exams, check-ups, and visits with sections for vital signs, review of systems, assessment, and plan.

### 📝 Office Tasks
Draft staff memos, policy updates, patient emails, and other administrative communications without ever leaving your local network.

---

## Privacy & HIPAA

**The Golden Rule:** Never enter real patient data into any AI prompt (local or public):
- Patient full name, DOB, MRN, SSN
- Diagnosis codes (ICD-10)
- Treatment details or medication names that identify the patient
- Any other PHI (Protected Health Information)

**What IS Safe:**
- Generic templating language with `[Patient Name]` placeholders
- Appointment reminder structures
- Office memos about policy changes
- Scheduling logic examples (no patient data)
- Form templates with blank fields

**Before every AI task, verify:**
- [ ] No real patient data in the prompt
- [ ] Only `[Patient Name]`, `[Date]`, `[Clinic Name]` placeholders used
- [ ] Ollama server running on local network only
- [ ] Model output reviewed before sending to patients
- [ ] All output stays on clinic premises

---

## Hardware Requirements

| Use Case | Minimum RAM | Recommended RAM | Model |
|----------|-------------|-----------------|-------|
| Light use (letters, templates) | 8 GB | 16 GB | Llama 3.2 (1B) |
| Moderate use, multiple users | 16 GB | 32 GB | Mistral 7B |
| Heavy, complex workflows | 32 GB+ | 64 GB+ | Llama 3.3 (70B) |

*All models run via Ollama with 4-bit quantization (`q4_k_m`) for optimal speed/quality balance.*

---

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.

---

## Credits

Created by **Asdale Dynamics, LLC** — beginner-friendly AI education, books, guides, and practical tools.

**Dylan Asdale**, RN → AI author & founder (Indiana, formed Oct 2026).  
*The Massive AI Manual* and *dylanasdale.github.io* explain AI "like a friend would": plain English, step by step, never condescending.

- 📖 [dylanasdale.github.io](https://dylanasdale.github.io)
- 💻 [GitHub: AsdaleDynamics](https://github.com/AsdaleDynamics)