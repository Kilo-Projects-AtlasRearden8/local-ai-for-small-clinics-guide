# Local AI for Small Clinics: Beginner Manual

Welcome to the beginner's guide to running local AI at your small clinic. This manual is designed for administrative staff, nurses, and small-clinic owners who need help with scheduling, documentation, and office tasks — without ever sending patient data to a public AI service.

## Chapter 1: Why Go Local?

Small clinics face a unique problem: they need the productivity boost of AI, but they cannot risk sending patient information to services like ChatGPT or Claude. A single accidental paste of a patient name or diagnosis into a public prompt can result in HIPAA violations costing $50,000 or more per incident.

This manual shows you how to run AI entirely on your own hardware. With Ollama and open-source LLMs, all processing stays on your clinic's network. Zero data leaves the building. No API keys. No subscriptions. Just free, local AI that you control.

After reading this manual, you will be able to:
- Install Ollama on a Windows, macOS, or Linux computer
- Pull and run open-source LLMs optimized for clinic work
- Generate scheduling letters, note templates, and office memos
- Maintain HIPAA compliance by design
- Train your staff in under 30 minutes

## Chapter 2: Getting Ollama Installed

Ollama makes it surprisingly simple to run large language models locally. Here's how to get started on any operating system.

### Installation by OS

**macOS:**
```bash
brew install ollama
```

**Windows:**
Download the installer from https://ollama.ai/download and run it. The installer adds Ollama to your PATH automatically.

**Linux:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

### Starting Ollama

After installation, start the Ollama server:

```bash
ollama serve
```

The first time you run this, Ollama will download models on demand. Make sure your clinic's firewall allows local network traffic on port 11434 (this is only for local communication between Ollama and your apps).

### Pulling a Model

Ollama comes with a few models pre-configured, but you'll want to pull one suited for clinic work. A good starting point:

```bash
ollama pull llama3.2
```

This model is 1 billion parameters, runs well on 8GB RAM, and handles everyday language tasks beautifully.

### Verifying Your Installation

```bash
ollama list
```

You should see `llama3.2` listed. Test it:

```bash
ollama run llama3.2 "Say hello in three sentences."
```

## Chapter 3: Generating Scheduling Letters

One of the most common tasks at any clinic is sending scheduling follow-ups. Whether it's a routine check-up reminder or a specialist referral, AI can draft these in seconds — entirely locally.

### Draft a Follow-Up Letter

Open your terminal and run:

```bash
ollama run llama3.2 <<'EOF'
Please draft a friendly scheduling follow-up letter for a patient who had a routine check-up on January 15, 2024 and needs a follow appointment in 2 weeks. Keep it warm and professional. Use [Patient Name] and [Clinic Name] as placeholders only. No real patient data, no medical details.
EOF
```

### Reusing Prompt Templates

Don't type the same prompt twice. Create a file called `scheduling-prompt.txt` with this content:

```
Write a friendly scheduling follow-up letter for a patient who recently had a clinic visit. Use [Patient Name] and [Clinic Name] as placeholders. No real patient data, no medical details. Keep it warm, professional, and under 200 words.
```

Then run:

```bash
ollama run llama3.2 < scheduling-prompt.txt
```

You can create template files for every common task: appointment reminders, cancellation notices, referral follow-ups, and more.

## Chapter 4: Note Templates

Clinical staff spend hours typing visit notes. AI can draft template structures in seconds, leaving the fine-tuning to you.

### Create a Physical Exam Template

```bash
ollama run llama3.2 <<'EOF'
Create a clinical note template for a 30-minute routine physical exam. Include these sections: vital signs, review of systems, assessment, and plan. Use placeholder tags like [Patient Name], [Date], [Provider Name]. Do not include any real patient information. Format as markdown with clear headings.
EOF
```

### Customizing Templates

The template above will give you a structure like:

```markdown
# Clinical Note - Physical Exam

**Patient:** [Patient Name]  
**Date:** [Date]  
**Provider:** [Provider Name]

## Vital Signs
- Blood Pressure: [__]
- Heart Rate: [__]
- Temperature: [__]
- Respiratory Rate: [__]

## Review of Systems
- [ ] Cardiovascular
- [ ] Respiratory
- [ ] Gastrointestinal
- [ ] Musculoskeletal
- [ ] Neurological

## Assessment
[Clinical assessment here]

## Plan
[Treatment plan here]
```

Edit the placeholders and sections to match your clinic's workflow.

## Chapter 5: Office Tasks

AI is great for everyday office communication. Here are a few more scenarios.

### Draft a Staff Memo

```bash
ollama run llama3.2 <<'EOF'
Write a brief memo to clinic staff about a new scheduling procedure starting next month. Keep it professional, friendly, and under 150 words. Use [Clinic Name] as the only placeholder.
EOF
```

### Compose an Email Response

```bash
ollama run llama3.2 <<'EOF'
Draft a polite email response to a patient who requested an appointment on a date we're fully booked. Offer alternative dates and keep the tone helpful and appreciative. Use [Clinic Name] as the only placeholder.
EOF
```

## Chapter 6: Privacy and HIPAA

This is the most important chapter. Follow these rules every time you use local AI at your clinic.

### The Golden Rule

**Never** enter any of the following into any AI prompt (local or public):
- Patient full name
- Date of birth
- Medical record number (MRN)
- Social Security number
- Diagnosis codes (ICD-10)
- Treatment details or medication names that identify the patient
- Any other PHI (Protected Health Information)

### What IS Safe to Use

You CAN safely use AI for these tasks with local Ollama:
- Drafting generic templating language with `[Patient Name]` placeholders
- Creating appointment reminder structures
- Writing office memos about policy changes
- Generating scheduling logic examples (no patient data)
- Creating form templates with blank fields

### Your Clinic's Checklist

Before running any AI task, verify:
- [ ] No real patient data is in the prompt
- [ ] Only [Patient Name], [Date], [Clinic Name] placeholders are used
- [ ] The Ollama server is running on your local network only
- [ ] The model output is reviewed before sending to any patient
- [ ] All output stays on clinic premises

### Disaster Recovery

If someone accidentally enters data:
1. Immediately stop the Ollama server: `ollama serve` then Ctrl+C
2. Clear any unsaved output
3. Review your prompt templates and remove any that might capture data
4. Reset your thinking: always start with placeholders only

## Chapter 7: Deploying at Scale

### On a Raspberry Pi

Yes, you can run local AI on a $50 Raspberry Pi 5! Here's what you need:
- Raspberry Pi 5 with 8GB RAM (or 4GB for simpler models)
- Power supply and SD card
- Ollama installed (arm64 build available)
- Connect to your clinic's local network

### Multiple Clinic Locations

If you have multiple clinics:
- Each site runs its own Ollama instance
- No data ever crosses clinic boundaries
- Share template files via USB or secure cloud sync (non-PHI)
- Centralize template management, not patient data

### Hardware Recommendations

| Use Case | RAM | Storage | Model Suggestion |
|----------|-----|---------|------------------|
| Light typing, prompts < 200 tokens | 8GB | 10GB SSD | Llama 3.2 (1B) |
| Moderate use, multiple users | 16GB | 20GB SSD | Llama 3.3 (70B Q4_K_M) |
| Heavy, real-time patient-facing | 32GB+ | 50GB+ SSD | Mixtral 8x7B or Mistral Large |

## Conclusion

You now have everything you need to start using local AI at your clinic. The key takeaways:

1. **Ollama** makes running LLMs locally as easy as running a Docker container
2. **All data stays on-premises** — HIPAA compliance by design
3. **Template-driven workflows** mean you type less, say more
4. **No ongoing costs** after the initial hardware setup
5. **30-minute training** for any staff member

Start with Chapter 2, install Ollama, pull Llama 3.2, and try the scheduling letter exercise in Chapter 3. Once you're comfortable, move on to note templates and office tasks.

Happy coding, and stay healthy — both your patients and your workflow!

---

## Quick Reference Commands

```bash
# Install Ollama
brew install ollama    # macOS
# Download from https://ollama.ai/download  # Windows
curl -fsSL https://ollama.ai/install.sh | sh  # Linux

# Start server
ollama serve

# Pull a model
ollama pull llama3.2

# List installed models
ollama list

# Run an interactive prompt
ollama run llama3.2

# Pipe a prompt from a file
ollama run llama3.2 < prompt.txt
```

---

*This manual is brought to you by Asdale Dynamics, LLC. Copyright (c) 2026 Asdale Dynamics, LLC. For more resources, visit dylanasdale.github.io.*