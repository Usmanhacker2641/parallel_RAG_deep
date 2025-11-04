# API Error Handling & Logging System

## Overview
The RAG system now features comprehensive error handling and logging for all LLM API integrations. The system provides detailed, user-friendly error messages with actionable solutions for common API issues.

## Features

### 🔑 Universal API Key Manager
- **Centralized key management** for all AI providers
- **Dynamic key loading** - reads from file on each request
- **API key validation** - format checking for common providers
- **Secure storage** - JSON file with environment variable fallback
- **Extensible** - easily add custom AI providers

### 📊 Supported Providers

#### Built-in Providers:
1. **OpenAI** (GPT-4, GPT-3.5-turbo)
   - Key format: `sk-...`
   - Docs: https://platform.openai.com/api-keys

2. **Google Gemini** (Gemini Pro, Vision)
   - Key format: `AIza...`
   - Docs: https://makersuite.google.com/app/apikey

3. **Anthropic Claude** (Claude-3 Sonnet/Opus/Haiku)
   - Key format: `sk-ant-...`
   - Docs: https://console.anthropic.com/account/keys

4. **Cohere** (Command, Command-Light)
   - Docs: https://dashboard.cohere.com/api-keys

5. **Hugging Face** (Any HF model)
   - Docs: https://huggingface.co/settings/tokens

6. **Azure OpenAI**
   - Docs: https://portal.azure.com

### 🚨 Error Types Handled

#### 1. Authentication Errors
**Symptoms:**
- Invalid API key
- Expired key
- Revoked access

**Error Message Format:**
```
❌ [Provider] Authentication Failed
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
❌ Invalid API Key
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Your [Provider] API key is invalid or has been revoked.

🔧 How to fix:
1. Go to Settings → API Keys
2. Get a valid API key from: [docs_url]
3. Update your API key
4. Try again
```

#### 2. Quota/Balance Exceeded
**Symptoms:**
- No credits remaining
- Free tier limit reached
- Billing issue

**Error Message Format:**
```
❌ [Provider] Quota Exceeded
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
💰 Your account has insufficient credits
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔧 How to fix:
1. Check your billing at: [billing_url]
2. Add payment method or purchase credits
3. Verify your usage limits
```

#### 3. Rate Limit Exceeded
**Symptoms:**
- Too many requests per minute
- Temporary throttling

**Error Message Format:**
```
❌ [Provider] Rate Limit Exceeded
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⏱️ Too many requests sent
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔧 How to fix:
1. Wait a few moments and try again
2. Implement request throttling
3. Check rate limits at: [limits_url]
```

#### 4. Connection Errors
**Symptoms:**
- Network timeout
- DNS resolution failure
- Service unavailable

**Error Message Format:**
```
❌ [Provider] Connection Error
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🌐 Unable to connect to servers
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔧 How to fix:
1. Check your internet connection
2. Verify service status: [status_url]
3. Check firewall/proxy settings
4. Try again in a few moments
```

#### 5. Content Blocked (Gemini)
**Symptoms:**
- Safety filters triggered
- Inappropriate content detected

**Error Message Format:**
```
❌ Gemini Content Blocked
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🛡️ Response blocked by safety filters
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔧 How to fix:
1. Rephrase your query
2. Avoid sensitive topics
3. Try a different approach
```

### 📝 Logging Levels

#### INFO Level
- Successful API calls
- Token usage metrics
- Key operations (save/delete/load)

#### DEBUG Level
- API key source (file/env/settings)
- Request details (prompt length, parameters)
- Response previews

#### WARNING Level
- API key validation issues
- Format warnings
- Non-critical errors

#### ERROR Level
- Authentication failures
- API errors with full stack traces
- System exceptions

### 🔧 API Endpoints

#### Save API Key
```bash
POST /config/api-keys
Body: {
  "provider": "openai",
  "api_key": "sk-..."
}
```

Response:
```json
{
  "status": "success",
  "message": "API key for openai saved",
  "validation": {
    "is_valid": true,
    "message": "Valid format"
  },
  "provider": {
    "name": "OpenAI",
    "models": ["gpt-4", "gpt-3.5-turbo"],
    "docs_url": "https://platform.openai.com/api-keys"
  }
}
```

#### Get API Keys (Masked)
```bash
GET /config/api-keys
```

Response:
```json
{
  "api_keys": {
    "openai": "sk-...1234",
    "gemini": "AIza...5678"
  },
  "configured": ["openai", "gemini"],
  "providers": [...]
}
```

#### Delete API Key
```bash
DELETE /config/api-keys/{provider}
```

#### Validate API Key
```bash
GET /config/api-keys/{provider}/validate
```

Response:
```json
{
  "configured": true,
  "is_valid": true,
  "message": "Valid format",
  "provider_info": {...},
  "masked_key": "sk-...1234"
}
```

#### Add Custom Provider
```bash
POST /config/providers/custom?provider_id=custom_llm
Body: {
  "name": "Custom LLM",
  "env_var": "CUSTOM_LLM_API_KEY",
  "models": ["custom-model-v1"],
  "docs_url": "https://example.com/docs"
}
```

#### Health Check
```bash
GET /config/health
```

Response:
```json
{
  "status": "healthy",
  "configured_providers": ["openai", "gemini"],
  "available_providers": ["openai", "gemini", "anthropic", ...],
  "total_configured": 2
}
```

### 💡 Usage Examples

#### Example 1: Query with Error Handling
```python
# User makes query
POST /generation/query
{
  "query": "What is machine learning?",
  "model": "gemini-pro"
}

# If API key invalid, receives:
{
  "error": "❌ Gemini Authentication Failed\n...\nGet a free key at: https://makersuite.google.com/app/apikey"
}
```

#### Example 2: Save API Key with Validation
```bash
# Save OpenAI key
curl -X POST http://localhost:8000/config/api-keys \
  -H "Content-Type: application/json" \
  -d '{
    "provider": "openai",
    "api_key": "sk-proj-..."
  }'

# Response includes validation
{
  "status": "success",
  "validation": {
    "is_valid": true,
    "message": "Valid format"
  }
}
```

### 🎯 Best Practices

1. **Always check health endpoint** before making requests
2. **Validate API keys** after saving using `/api-keys/{provider}/validate`
3. **Monitor logs** for WARNING/ERROR messages
4. **Implement retry logic** for rate limit errors
5. **Handle errors gracefully** in the frontend
6. **Rotate API keys** regularly for security

### 🔍 Debugging Tips

1. **Check logs** in `Backend/logs/` for detailed error traces
2. **Verify API key format** using validation endpoint
3. **Test connection** using health check endpoint
4. **Review provider status pages** if connection errors persist
5. **Check environment variables** if file loading fails

### 🚀 Adding New Providers

```python
# Add custom provider dynamically
POST /config/providers/custom?provider_id=new_provider
{
  "name": "New AI Provider",
  "env_var": "NEW_PROVIDER_API_KEY",
  "models": ["model-1", "model-2"],
  "docs_url": "https://newprovider.com/docs"
}

# Save API key
POST /config/api-keys
{
  "provider": "new_provider",
  "api_key": "npk-..."
}

# Use in query
POST /generation/query
{
  "query": "Test query",
  "model": "model-1"
}
```

### 📈 Token Usage Tracking

All LLM clients now log token usage:
```
INFO - Usage - Prompt tokens: 150, Completion tokens: 300, Total: 450
```

This helps with:
- Cost tracking
- Performance optimization
- Quota monitoring

### 🔒 Security Features

1. **API keys never logged** in plain text
2. **Masked display** in GET requests (sk-...1234)
3. **File-based storage** with restricted permissions
4. **Environment variable fallback** for containerized deployments
5. **Validation** prevents obviously invalid keys

### 🌐 Multi-Provider Support

The system seamlessly switches between providers:
```python
# Query with different models
{
  "query": "Test",
  "model": "gpt-4"  # Uses OpenAI
}

{
  "query": "Test",
  "model": "gemini-pro"  # Uses Gemini
}

{
  "query": "Test",
  "model": "claude-3-sonnet"  # Uses Claude
}
```

Each provider has independent:
- API key storage
- Error handling
- Usage tracking
- Validation rules

## Architecture

```
┌─────────────────────────────────────────┐
│         API Key Manager                 │
│  - Centralized key storage              │
│  - Dynamic loading                      │
│  - Format validation                    │
│  - Provider registry                    │
└────────────┬────────────────────────────┘
             │
      ┌──────┴──────┐
      │             │
┌─────▼─────┐ ┌────▼──────┐ ┌────▼──────┐
│  OpenAI   │ │  Gemini   │ │  Claude   │
│  Client   │ │  Client   │ │  Client   │
│           │ │           │ │           │
│ - Auth    │ │ - Auth    │ │ - Auth    │
│ - Rate    │ │ - Quota   │ │ - Rate    │
│ - Conn    │ │ - Safety  │ │ - Conn    │
│ - Quota   │ │ - Timeout │ │ - Status  │
└───────────┘ └───────────┘ └───────────┘
```

## Conclusion

This comprehensive error handling system ensures:
- ✅ **Clear error messages** for users
- ✅ **Detailed logging** for debugging
- ✅ **Graceful degradation** on failures
- ✅ **Security** through key masking
- ✅ **Extensibility** for new providers
- ✅ **Production-ready** error management
