# 🏠 Ollama Local LLM Integration Guide

## 🎉 What's New: Automatic Local Fallback!

Your RAG system now **automatically falls back to local Ollama models** when:
- ❌ No API keys are configured
- ❌ API keys are invalid or expired
- ❌ API rate limits are exceeded
- ❌ API services are down
- ❌ No internet connection

**No more errors! Your queries will always get answered!** 🚀

---

## 🚀 Quick Start (3 Steps)

### Step 1: Install Ollama

**Windows:**
1. Download from: https://ollama.ai/download
2. Run the installer
3. Ollama will start automatically

**Linux:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

**macOS:**
```bash
brew install ollama
```

### Step 2: Pull phi4-mini (Recommended)

Open terminal/command prompt and run:
```bash
ollama pull phi4-mini
```

**Why phi4-mini?**
- ✅ Small size (~2GB)
- ✅ Fast inference
- ✅ Good quality
- ✅ Works offline
- ✅ FREE forever!

### Step 3: Start Ollama Server

```bash
ollama serve
```

**That's it!** 🎊 Your RAG system will now use local models as fallback.

---

## 📦 Recommended Models

### **phi4-mini** (BEST CHOICE) ⭐
```bash
ollama pull phi4-mini
```
- Size: ~2GB
- Speed: Very Fast
- Quality: Excellent
- Use Case: General queries, RAG tasks

### **llama2** (POPULAR)
```bash
ollama pull llama2
```
- Size: ~4GB
- Speed: Fast
- Quality: Very Good
- Use Case: General purpose

### **mistral** (POWERFUL)
```bash
ollama pull mistral
```
- Size: ~4GB
- Speed: Fast
- Quality: Excellent
- Use Case: Complex reasoning

### **codellama** (CODING)
```bash
ollama pull codellama
```
- Size: ~4GB
- Speed: Fast
- Quality: Excellent
- Use Case: Code-related queries

### **phi** (TINY)
```bash
ollama pull phi
```
- Size: ~1.3GB
- Speed: Ultra Fast
- Quality: Good
- Use Case: Simple queries, testing

---

## 🔧 How It Works

### Fallback Flow

```
User Query
    ↓
Try API Models (Gemini, OpenAI, Claude)
    ↓
API Failed? ──No──→ Return API Response ✅
    ↓
   Yes
    ↓
Check Ollama Running? ──No──→ Show Setup Instructions ℹ️
    ↓
   Yes
    ↓
Check Model Installed? ──No──→ Show Install Instructions ℹ️
    ↓
   Yes
    ↓
Generate with Ollama ──→ Return Local Response ✅
```

### Priority Order

The system tries models in this order:
1. **phi4-mini** (if installed)
2. **phi4** (if installed)
3. **llama2** (if installed)
4. **mistral** (if installed)
5. **phi** (if installed)

---

## 🧪 Testing

### Test 1: API with Fallback
1. **Don't configure any API keys**
2. Go to http://localhost:3000
3. Enter query: "What is machine learning?"
4. **Result:** Ollama will answer automatically! 🎉

### Test 2: Verify Ollama
```bash
# Check if Ollama is running
ollama list

# Test a query
ollama run phi4-mini "What is AI?"
```

### Test 3: Check Logs
```bash
# Backend logs will show:
# ⚠️ All API models failed. Trying Ollama fallback...
# ✅ Ollama is available! Using local model as fallback
# 🎯 Found installed Ollama model: phi4-mini
# ✅ Ollama fallback successful: phi4-mini (1234ms)
```

---

## 📊 Performance Comparison

| Model | Size | Speed | Quality | Cost | Offline |
|-------|------|-------|---------|------|---------|
| **Gemini 2.5 Flash** | API | Very Fast | Excellent | Free Tier | ❌ No |
| **GPT-4** | API | Fast | Excellent | Paid | ❌ No |
| **phi4-mini (Ollama)** | 2GB | Fast | Very Good | FREE | ✅ Yes |
| **llama2 (Ollama)** | 4GB | Fast | Very Good | FREE | ✅ Yes |
| **mistral (Ollama)** | 4GB | Fast | Excellent | FREE | ✅ Yes |

---

## ⚙️ Configuration

### Change Ollama URL (Advanced)

If Ollama is running on a different port or server:

**Environment Variable:**
```bash
export OLLAMA_BASE_URL=http://localhost:11434
```

**Or edit backend code:**
```python
# Backend/app/services/llm/ollama_client.py
ollama_client = OllamaClient(base_url="http://your-server:11434")
```

---

## 🔍 Troubleshooting

### "Ollama is not running"

**Fix:**
```bash
# Start Ollama server
ollama serve
```

### "Model not installed"

**Fix:**
```bash
# Install phi4-mini
ollama pull phi4-mini

# Or install any other model
ollama pull llama2
```

### "Connection refused"

**Check:**
```bash
# Verify Ollama is listening
netstat -ano | findstr "11434"

# Or on Linux/Mac
lsof -i :11434
```

### "Slow generation"

**Solutions:**
1. Use smaller models (phi4-mini, phi)
2. Reduce max_tokens in query
3. Upgrade RAM/GPU
4. Use API models when internet available

### "Out of memory"

**Fix:**
```bash
# Use smaller model
ollama pull phi    # Only 1.3GB

# Or close other applications
```

---

## 📖 Advanced Usage

### Run Specific Ollama Model

Edit your query request to specify:
```json
{
  "query": "What is AI?",
  "models": ["ollama/phi4-mini"],
  "parameters": {
    "temperature": 0.7,
    "max_tokens": 2048
  }
}
```

### Check Available Models

```bash
# Via terminal
ollama list

# Via API
curl http://localhost:11434/api/tags
```

### Custom Model Parameters

```python
# Backend code
response = await ollama_client.generate(
    model="phi4-mini",
    prompt="Your prompt",
    temperature=0.5,      # Lower = more focused
    max_tokens=1024,      # Limit response length
    top_p=0.9,           # Nucleus sampling
    top_k=40             # Top-k sampling
)
```

---

## 🎯 Best Practices

### 1. **Install phi4-mini First**
Always install phi4-mini as primary fallback:
```bash
ollama pull phi4-mini
```

### 2. **Keep Ollama Running**
Set Ollama to start on system boot:
- **Windows:** Add to Startup folder
- **Linux:** Create systemd service
- **macOS:** Add to Login Items

### 3. **Monitor Resource Usage**
- Check RAM usage: `Task Manager` (Windows) or `htop` (Linux)
- Close unused apps when running large models
- Use smaller models on low-spec systems

### 4. **Update Models Regularly**
```bash
# Update all models
ollama list | awk '{print $1}' | tail -n +2 | xargs -I {} ollama pull {}
```

### 5. **Hybrid Strategy**
- Use API models for complex queries (when online)
- Use Ollama for simple queries (always works)
- System handles this automatically!

---

## 🌐 Use Cases

### ✅ Perfect for Ollama Fallback
- Simple Q&A
- Document summarization
- Text classification
- Offline demos
- Privacy-sensitive data
- No internet environments
- Testing without API costs

### ⚡ Better with API Models
- Real-time data queries
- Multi-language translation
- Very long documents
- Complex reasoning chains
- Latest information

---

## 💡 Tips & Tricks

### Speed Up Inference
```bash
# Use GPU if available (requires CUDA)
# Ollama automatically uses GPU when detected

# Check GPU usage
nvidia-smi    # On Linux/Windows with NVIDIA GPU
```

### Save Disk Space
```bash
# Remove unused models
ollama rm model-name

# Clean up old versions
ollama prune
```

### Batch Processing
```python
# Process multiple queries
queries = ["What is AI?", "Explain ML", "Define NLP"]
for query in queries:
    response = await ollama_client.generate("phi4-mini", query)
    print(response)
```

---

## 📚 Additional Resources

- **Ollama Website:** https://ollama.ai
- **Model Library:** https://ollama.ai/library
- **GitHub:** https://github.com/ollama/ollama
- **Discord Community:** https://discord.gg/ollama

---

## 🎊 Summary

### Before Ollama Integration
❌ API key required  
❌ Internet required  
❌ Queries fail without API  
❌ Costs money (after free tier)  

### After Ollama Integration
✅ Works without API keys  
✅ Works offline  
✅ Automatic fallback  
✅ **FREE forever!**  
✅ **No more query failures!**  

---

## 🚀 Quick Command Reference

```bash
# Install Ollama
curl -fsSL https://ollama.ai/install.sh | sh

# Install phi4-mini
ollama pull phi4-mini

# Start server
ollama serve

# List models
ollama list

# Test model
ollama run phi4-mini "Hello!"

# Remove model
ollama rm model-name
```

---

**🎉 Your RAG system is now bulletproof with local fallback! 🎉**

No API key? No problem! 🚀
