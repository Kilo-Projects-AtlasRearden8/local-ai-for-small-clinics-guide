# Local AI for Small Clinics: Model Selection Guide

Not all open-source models are created equal. This guide helps clinic administrators choose the right model for their needs, balancing capability, hardware requirements, and privacy.

## Choosing Your First Model

When starting with local AI at a small clinic, the most important decision is which model to run. Here's a practical breakdown.

### Model Size vs. Hardware

| Model | Parameter Size | RAM Required | Approx. Cost | Best For |
|-------|---------------|-------------|--------------|----------|
| Llama 3.2 | 1B parameters | 8GB RAM minimum | Free | Drafting letters, simple templates, staff memos |
| Llama 3.1 | 8B parameters | 16GB RAM recommended | Free | More detailed notes, complex Q&A, basic analysis |
| Mistral 7B | 7B parameters | 16GB RAM minimum | Free | Balanced capability, good all-rounder |
| Llama 3.3 | 70B parameters | 48GB+ RAM | Free (if you have hardware) | Complex clinical decision support, large-scale analysis |

### Why Smaller Models Work for Clinics

You might wonder: "Can a small model really help with clinic work?" The answer is yes, because 90% of clinic AI tasks are:
- Formatting and templating
- Drafting generic communication
- Creating structured data entry helpers
- Summarizing non-identifiable information

You don't need GPT-4 level capability for these tasks. Llama 3.2 (1B parameters) runs perfectly fine on a laptop with 8GB RAM and handles all the scenarios in this manual.

### Quantization: Making Models Smaller

You'll see model names like `llama3.2:1b-q4_k_m`. The `q4_k_m` part refers to quantization — a technique that reduces model size with minimal quality loss. Higher quantization numbers mean smaller files:

- `q4_k_m` — 4-bit, good balance, runs on 8GB RAM
- `q5_k_m` — 5-bit, better quality, needs 12GB RAM
- `q8_0` — 8-bit, near-full quality, needs 16GB+ RAM

**Start with `q4_k_m`**. You can always upgrade later.

### Pulling Models with Ollama

```bash
# Download Llama 3.2 at 4-bit quantization
ollama pull llama3.2

# Download at a specific quantization
ollama pull llama3.2:q4_k_m

# See all available versions
ollama tags llama3.2
```

### Model Recommendations for Clinics

**For a first clinic deployment:**
```bash
ollama pull llama3.2
```
This 1B parameter model at default quantization runs on 8GB RAM, handles all the scheduling letters, note templates, and office tasks in this manual, and costs exactly $0.

**If you have 16GB RAM and want better quality:**
```bash
ollama pull mistral
```
The Mistral 7B model provides noticeably better reasoning and instruction following, still fits in 16GB with 4-bit quantization.

**If you have 32GB+ RAM and want the best local experience:**
```bash
ollama pull llama3.3
```
The 70B parameter model at 4-bit quantization gives you capability close to GPT-3.5, perfect for complex clinic workflows.

### Switching Models

If you start with Llama 3.2 and want to try Mistral:

```bash
# Pull the new model
ollama pull mistral

# List what you have
ollama list

# Run the new model
ollama run mistral "Draft a scheduling follow-up letter..."
```

The transition is seamless — same commands, different model.

### Ethics and Model Selection

When choosing a model for clinic use:
- Prefer models trained on public, permissive data
- Avoid models with unknown training data sources
- Local models give you full control over data flow
- Never use a model that secretly phones home with your prompts

All Ollama models run entirely offline by default. If you're unsure, start with the smaller, more transparent models.

---

## Quick Comparison

| Task | Minimum Model | Recommended |
|------|--------------|-------------|
| Scheduling letter | Llama 3.2 (1B) | Llama 3.2 (1B) |
| Note template draft | Llama 3.2 (1B) | Mistral 7B |
| Staff memo | Llama 3.2 (1B) | Llama 3.2 (1B) |
| Patient summary (de-identified) | Mistral 7B | Llama 3.3 (70B) |
| Clinical Q&A | Mistral 7B | Llama 3.3 (70B) |

---

*Copyright (c) 2026 Asdale Dynamics, LLC. For more resources, visit dylanasdale.github.io.*