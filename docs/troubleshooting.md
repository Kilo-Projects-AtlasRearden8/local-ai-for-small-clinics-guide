# Local AI for Small Clinics: Troubleshooting Guide

Even with the simplest tools, things sometimes don't work as expected. This guide covers the most common issues clinic staff encounter when setting up and using local AI, with quick fixes you can try yourself.

## Model Won't Start

### Symptoms
- `ollama serve` starts but `ollama run llama3.2` hangs
- Error: "context length exceeded" or "memory error"
- Model appears in `ollama list` but won't generate text

### Quick Fixes

1. **Restart Ollama**
   ```bash
   # Stop current server (Ctrl+C in the terminal)
   # Restart
   ollama serve
   ```

2. **Try a smaller quantization**
   ```bash
   # Pull the q3 version instead
   ollama pull llama3.2-q3_K_S
   
   # Run the smaller model
   ollama run llama3.2-q3_K_S
   ```

3. **Check available RAM**
   ```bash
   # On Linux/macOS
   free -h
   
   # Minimum for any model: 8GB
   # Recommended: 16GB+
   ```

### If Nothing Works
- Reinstall Ollama: `brew reinstall ollama` (macOS) or download the latest from ollama.ai
- Check Docker is not interfering (Ollama uses similar port 11434)
- Ensure no other process is using port 11434

## Slow Generation

### Symptoms
- Model responds after 30+ seconds
- Stuttering or chunky text output
- High CPU usage making other apps slow

### Quick Fixes

1. **Close other applications** — LLMs are RAM-intensive
2. **Use a more quantized model** — `q3_K_S` vs `q5_K_M`
3. **Enable GPU if available** — Ollama can use Apple Metal (Mac) or NVIDIA CUDA

### On macOS with Apple Silicon
```bash
# Ollama automatically uses Metal, no extra setup needed
ollama serve

# Check if using Metal
top -o cpu
```

### On Windows/Linux with NVIDIA GPU
```bash
# Install NVIDIA drivers first
# Then Ollama will auto-detect CUDA

ollama serve
# Generation will use GPU automatically
```

## Common Error Messages

### "pull failed: rpc error: code = Unknown = context canceled"
- **Cause**: Network interruption during download
- **Fix**: Re-run `ollama pull llama3.2`. It resumes where it left off.

### "no such model: llama3.2"
- **Cause**: Model not downloaded yet
- **Fix**: `ollama pull llama3.2`

### "context length exceeded"
- **Cause**: Prompt + output too long for the model's context window
- **Fix**: Shorten your prompt, or use a model with a larger context window

### "process already running"
- **Cause**: Another `ollama serve` is already running
- **Fix**: Ctrl+C the existing one, then start a new one

## Permission Errors

### "permission denied: ollama serve"
- **Cause**: Not running terminal as administrator/root (sometimes on Linux)
- **Fix**: On Linux, prepend with `sudo`: `sudo ollama serve`
- **Note**: On macOS/Windows, this shouldn't happen

### "permission denied" writing to folder
- **Cause**: Ollama data folder not writable
- **Fix**: Check your Ollama directory permissions. Default is `~/.ollama` on Linux/Mac.

## Model Output Seems Wrong

### Symptoms
- Text repeats itself
- Model ignores your placeholders
- Output is in an unexpected language

### Quick Fixes

1. **Restart the model**
   ```bash
   ollama stop llama3.2
   ollama run llama3.2
   ```

2. **Use English prompts only** — Some models behave better with English-only input

3. **Add explicit instructions**
   ```
   Please respond in English. Use [Patient Name] as the only patient placeholder.
   ```

4. **Try a different quantization**
   ```bash
   ollama pull llama3.2-q4_K_M
   ollama run llama3.2-q4_K_M
   ```

## Network and Multi-Computer setups

### Running Ollama on a Server, Using from a Laptop

If your clinic has a dedicated server running Ollama:

1. **Find the server's IP address**
   - On the server: `ip addr` (Linux) or `ifconfig` 
   - Or visit: whatismyipaddress.com on a browser on the server

2. **Start Ollama with host binding**
   ```bash
   # On the server machine
   ollama serve --host 0.0.0.0
   ```

3. **From any other computer on the network**
   ```bash
   # Set the OLLAMA_HOST environment variable
   export OLLAMA_HOST=192.168.1.100:11434
   
   # Or just run prompts normally — Ollama may auto-detect
   ollama run llama3.2 "Your prompt here"
   ```

4. **Firewall note**: Ensure port 11434 is open on the server's firewall for local network traffic only

### Same-Network Limitations

- Ollama is designed for **local network** use only
- Do NOT expose Ollama to the public internet
- All patient data stays within your clinic's network
- Each clinic location should have its own Ollama instance

## Updating and Maintaining Your Setup

### Adding a New Model

```bash
ollama pull mistral
ollama list
ollama run mistral "Your prompt here"
```

### Removing a Model

```bash
ollama rm mistral
# Removes the model from your system
```

### Updating Ollama

```bash
# macOS
brew upgrade ollama

# Windows
# Download and re-run the installer

# Linux
curl -fsSL https://ollama.ai/install.sh | sh
```

### Backing Up Your Models

Ollama stores models in `~/.ollama/models` on Linux/macOS. You can copy this folder to another machine with Ollama installed to transfer your models without re-downloading.

---

## When to Call It Quits and Try Another Approach

Most issues resolve with the fixes above. But if you experience:

1. **Frequent crashes** — Your hardware may not meet minimum requirements (8GB RAM absolute minimum)
2. **Models won't start after OS update** — May need to reinstall Ollama
3. **Security concerns** — If you suspect your Ollama instance has been compromised, delete the model folder and reinstall

### Safe Uninstall

```bash
# Stop the server first (Ctrl+C)
# Then remove
# macOS: rm -rf ~/.ollama
# Windows: Delete the Ollama folder from Program Files
# Linux: rm -rf ~/.ollama
```

---

## Quick Diagnosis Checklist

When something isn't working, run through this list:

- [ ] `ollama serve` is running (no errors in terminal)
- [ ] Model is pulled: `ollama list` shows your model
- [ ] RAM meets minimum (8GB, 16GB recommended)
- [ ] Prompt uses only [Patient Name] placeholders, no real PHI
- [ ] Firewall allows local port 11434 traffic
- [ ] Try `ollama run llama3.2 "Hello"` as a test
- [ ] Restart: `Ctrl+C` then `ollama serve`

---

*Copyright (c) 2026 Asdale Dynamics, LLC. For more resources, visit dylanasdale.github.io.*