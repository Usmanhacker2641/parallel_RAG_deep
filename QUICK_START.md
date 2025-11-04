# 🚀 Quick Start Guide - Enhanced Error Handling System

## What's New?

Your RAG system now has **production-grade error handling** with:
- ✨ **Beautiful error messages** that actually help you fix issues
- 🔑 **Universal API key management** for any AI provider
- 📊 **Detailed logging** so you know what's happening
- 🛡️ **Secure key storage** with automatic validation
- 🌐 **Support for unlimited AI providers** - not just OpenAI!

## Quick Setup (5 Minutes)

### Step 1: Start the Backend
```bash
cd Backend
python main.py
```

You should see:
```
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Step 2: Add Your API Keys

#### Option A: Using Frontend (Recommended)
1. Open frontend: http://localhost:3000
2. Go to **Settings** → **API Keys**
3. Select provider (OpenAI, Gemini, Claude, etc.)
4. Paste your API key
5. Click **Save**
6. ✅ You'll see validation feedback!

#### Option B: Using API
```bash
# Save OpenAI key
curl -X POST http://localhost:8000/config/api-keys \
  -H "Content-Type: application/json" \
  -d '{
    "provider": "openai",
    "api_key": "sk-proj-YOUR_KEY_HERE"
  }'

# Save Gemini key (FREE!)
curl -X POST http://localhost:8000/config/api-keys \
  -H "Content-Type: application/json" \
  -d '{
    "provider": "gemini",
    "api_key": "AIzaSy_YOUR_KEY_HERE"
  }'
```

### Step 3: Verify Setup
```bash
# Check health
curl http://localhost:8000/config/health

# You'll see:
{
  "status": "healthy",
  "configured_providers": ["openai", "gemini"],
  "total_configured": 2
}
```

### Step 4: Make Your First Query
```bash
curl -X POST http://localhost:8000/generation/query \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What is machine learning?",
    "model": "gemini-pro"
  }'
```

## 🔑 Where to Get FREE API Keys

### Google Gemini (RECOMMENDED - 100% FREE!)
1. Go to: https://makersuite.google.com/app/apikey
2. Click **"Get API Key"**
3. Copy the key (starts with `AIza`)
4. Paste in settings
5. **Free tier**: 60 requests/minute, no credit card needed!

### OpenAI (Paid)
1. Go to: https://platform.openai.com/api-keys
2. Click **"Create new secret key"**
3. Copy the key (starts with `sk-`)
4. Add payment method
5. **Pricing**: ~$0.002/1K tokens

### Anthropic Claude (Free Trial)
1. Go to: https://console.anthropic.com/account/keys
2. Sign up for account
3. Get $5 free credit
4. Copy key (starts with `sk-ant-`)

## 🎯 Error Handling Examples

### Scenario 1: Invalid API Key
**You'll see:**
```
❌ OpenAI Authentication Failed
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
❌ Invalid API Key
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Your OpenAI API key is invalid or has been revoked.

🔧 How to fix:
1. Go to Settings → API Keys
2. Get a valid API key from: https://platform.openai.com/api-keys
3. Update your OpenAI API key
4. Try again
```

**What to do:** Get a new API key from the link provided!

### Scenario 2: Ran Out of Credits
**You'll see:**
```
❌ OpenAI Quota Exceeded
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
💰 Your OpenAI account has insufficient credits
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔧 How to fix:
1. Check your billing at: https://platform.openai.com/account/billing
2. Add payment method or purchase credits
3. Verify your usage limits
```

**What to do:** 
- **Option 1**: Add credits to OpenAI account
- **Option 2**: Switch to FREE Gemini: Change model to `gemini-pro`!

### Scenario 3: Too Many Requests
**You'll see:**
```
❌ Gemini Rate Limit Exceeded
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⏱️ Too many requests sent
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔧 How to fix:
1. Wait a few moments and try again
2. Consider implementing rate limiting

Free tier limits:
• 60 requests per minute
```

**What to do:** Wait 10-20 seconds and try again!

### Scenario 4: Content Blocked
**You'll see:**
```
❌ Gemini Content Blocked
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🛡️ Response blocked by safety filters
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔧 How to fix:
1. Rephrase your query to be more specific
2. Avoid potentially sensitive topics
3. Try a different approach to your question
```

**What to do:** Rephrase your query or try a different model!

## 🔧 Common Tasks

### Check Which Providers Are Configured
```bash
curl http://localhost:8000/config/api-keys
```

Response:
```json
{
  "api_keys": {
    "openai": "sk-...1234",
    "gemini": "AIza...5678"
  },
  "configured": ["openai", "gemini"]
}
```

### Validate an API Key
```bash
curl http://localhost:8000/config/api-keys/openai/validate
```

Response:
```json
{
  "configured": true,
  "is_valid": true,
  "message": "Valid format",
  "masked_key": "sk-...1234"
}
```

### Switch Between Models
```bash
# Use GPT-4
POST /generation/query
{"query": "...", "model": "gpt-4"}

# Use Gemini (FREE!)
POST /generation/query
{"query": "...", "model": "gemini-pro"}

# Use Claude
POST /generation/query
{"query": "...", "model": "claude-3-sonnet"}
```

### Delete an API Key
```bash
curl -X DELETE http://localhost:8000/config/api-keys/openai
```

### Add Custom AI Provider
```bash
curl -X POST "http://localhost:8000/config/providers/custom?provider_id=my_llm" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "My Custom LLM",
    "models": ["custom-v1"],
    "docs_url": "https://example.com/docs"
  }'
```

## 📊 Monitoring & Debugging

### View Logs
Logs are in: `Backend/logs/app.log`

**What to look for:**
```
✓ Success indicators
❌ Error messages with stack traces
INFO - Normal operations
ERROR - Problems that need attention
```

### Health Check
```bash
curl http://localhost:8000/config/health
```

**Green status:**
```json
{
  "status": "healthy",
  "configured_providers": ["openai", "gemini"],
  "total_configured": 2
}
```

### Usage Tracking
Every API call logs usage:
```
INFO - Usage - Prompt tokens: 150, Completion tokens: 300, Total: 450
```

Use this to:
- Monitor costs
- Optimize prompts
- Track quota usage

## 💡 Pro Tips

### Tip 1: Use Free Gemini for Development
```bash
# Get free Gemini key: https://makersuite.google.com/app/apikey
# 60 requests/minute, no credit card!

POST /generation/query
{
  "query": "Explain quantum computing",
  "model": "gemini-pro"
}
```

### Tip 2: Check Validation Before Saving
Keys are validated automatically:
```json
{
  "validation": {
    "is_valid": true,
    "message": "Valid format"
  }
}
```

### Tip 3: Monitor API Keys
```bash
# Check all configured providers
curl http://localhost:8000/config/providers
```

### Tip 4: Error Messages Have Solutions
Every error includes:
- ❌ What went wrong
- 🔧 How to fix it
- 🔗 Links to get help
- 📝 Technical details

### Tip 5: Test Connection
```bash
# Simple health check
curl http://localhost:8000/config/health

# If "healthy" → system is ready!
```

## 🆘 Troubleshooting

### Problem: "API key not configured"
**Solution:** Add your API key via Settings or API

### Problem: "Quota exceeded"
**Solution:** 
1. Check billing at provider's website
2. Switch to free Gemini
3. Add credits

### Problem: "Connection error"
**Solution:**
1. Check internet connection
2. Verify provider status page
3. Check firewall settings

### Problem: "Invalid request"
**Solution:** Check model name and parameters

### Problem: Can't save API key
**Solution:**
1. Check file permissions on `data/api_keys.json`
2. Verify backend is running
3. Check logs for errors

## 📚 Documentation

**Complete guides:**
- `Backend/docs/API_ERROR_HANDLING.md` - Full error handling guide
- `Backend/docs/IMPLEMENTATION_SUMMARY.md` - Technical overview
- This file - Quick start guide

## 🎉 You're Ready!

Your system now has:
- ✅ Beautiful error messages
- ✅ Secure API key management
- ✅ Support for multiple AI providers
- ✅ Detailed logging
- ✅ Health monitoring
- ✅ Validation and security

**Start making queries and enjoy the enhanced experience!** 🚀

### Need Help?
1. Check error message (they're designed to help!)
2. Review logs in `Backend/logs/`
3. Visit provider documentation links in errors
4. Check health endpoint for system status

---

**Remember:** Gemini is FREE and works great for testing! 🎁
Get your key: https://makersuite.google.com/app/apikey
