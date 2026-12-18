# Local AI for Small Clinics Guide

Beginner manual for small clinic staff who need admin help but worry about pasting patient details into public AI.

## Usage

Copy-paste these commands to get started:

```bash
# Install Ollama
brew install ollama    # macOS
# Download from https://ollama.ai/download  # Windows
curl -fsSL https://ollama.ai/install.sh | sh  # Linux

# Start the server
ollama serve

# Pull a model
ollama pull llama3.2

# Run a scheduling letter
ollama run llama3.2 <<'EOF'
Please draft a friendly scheduling follow-up letter. Use [Patient Name] and [Clinic Name] as placeholders.
EOF
```

## Table of Contents

1. [Why Local AI for Clinics](#why-local-ai-for-clinics)
2. [Getting Started](#getting-started)
3. [Ollama Setup](#ollama-setup)
4. [Scheduling Letters](#scheduling-letters)
5. [Note Templates](#note-templates)
6. [Office Tasks](#office-tasks)
7. [Privacy & HIPAA](#privacy--hipaa)
8. [License](#license)

## Why Local AI for Clinics

Small clinics cannot risk sending patient data to public AI services. This guide shows how to run AI entirely offline with Ollama on existing clinic hardware — no patient data ever leaves the building.

- Zero data leaves the clinic
- Free open-source models
- Deployable on $50 Raspberry Pi
- Full HIPAA compliance by design
- Staff can be trained in 30 minutes

## Getting Started

### Prerequisites

- A Windows/macOS/Linux computer on the clinic network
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

### Pull a small medical-friendly model

```bash
ollama pull llama3.2
```

## Ollama Setup

Start the Ollama server:

```bash
ollama serve
```

Verify it's running:

```bash
ollama list
```

### Test your installation

```bash
ollama run llama3.2 "Hello, this is a test prompt."
```

## Scheduling Letters

### Generate a patient scheduling follow-up letter

```bash
ollama run llama3.2 <<'EOF'
Please draft a friendly scheduling follow-up letter for a patient who had a routine check-up on 2024-01-15 and needs a follow appointment in 2 weeks. Keep it warm and professional, no patient IDs or specific medical details. Just use placeholder like [Patient Name] and [Clinic Name].
EOF
```

### Create a reusable prompt template

Save this as `scheduling-prompt.txt`:

```
Write a friendly scheduling follow-up letter for a patient who recently had a clinic visit. Use [Patient Name] and [Clinic Name] as placeholders. No real patient data, no medical details. Keep it warm, professional, and under 200 words.
```

Use it:

```bash
ollama run llama3.2 < scheduling-prompt.txt
```

## Note Templates

### Generate a clinical note template

```bash
ollama run llama3.2 <<'EOF'
Create a clinical note template for a 30-minute routine physical exam. Include sections for: vital signs, review of systems, assessment, and plan. Use placeholder tags like [Patient Name], [Date], [Provider Name]. Do not include any real patient information.
EOF
```

## Office Tasks

### Draft a memo to staff about new scheduling procedure

```bash
ollama run llama3.2 <<'EOF'
Write a brief memo to clinic staff about a new scheduling procedure starting next month. Keep it professional, friendly, and under 150 words. Use [Clinic Name] as the only placeholder.
EOF
```

## Privacy & HIPAA

- **Never** paste real patient names, DOBs, MRNs, or diagnoses into any AI prompt
- All processing occurs on-premises with Ollama
- No internet connection required after model download
- Audit logs: everything stays on your clinic network
- If using multiple models, keep them on the same secured network

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.