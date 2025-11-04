# API Configuration Guide

## ⚠️ IMPORTANT: API Keys Required for Query Feature

The RAG Multimodal System requires API keys from LLM providers to function properly.

## Error Messages You'll See Without API Keys

If you try to query without configuring API keys, you'll see:
- ❌ **"Request failed with status code 404"** 
- ❌ **"An error occurred"** for GPT-4, Gemini, Claude

## How to Get API Keys

### 1. OpenAI (for GPT-4, GPT-3.5)
- Go to: https://platform.openai.com/api-keys
- Sign up or log in
- Click "Create new secret key"
- Copy the key (starts with `sk-`)
- **Cost**: Pay-as-you-go (GPT-3.5: $0.002/1K tokens, GPT-4: $0.03/1K tokens)

### 2. Google Gemini (for Gemini Pro)
- Go to: https://makersuite.google.com/app/apikey
- Sign in with Google account
- Click "Create API Key"
- Copy the key (starts with `AIza`)
- **Cost**: Free tier available (60 queries per minute)

### 3. Anthropic Claude (for Claude-3)
- Go to: https://console.anthropic.com/
- Sign up for account
- Navigate to API Keys
- Create new key
- Copy the key (starts with `sk-ant-`)
- **Cost**: Pay-as-you-go ($15/million tokens)

## How to Configure API Keys in the Application

### Method 1: Using the Web Interface (Recommended)
1. **Start the application**
2. **Go to Settings tab**
3. **Scroll to "API Configuration" section**
4. **Enter your API keys**:
   - OpenAI API Key: `sk-...`
   - Gemini API Key: `AIza...`
   - Anthropic API Key: `sk-ant-...`
5. **Click "Save"**
6. **Refresh the page** - keys should persist!

### Method 2: Using the .env File
1. **Open** `Backend/.env`
2. **Replace placeholder values**:
   ```
   OPENAI_API_KEY=sk-your_actual_key_here
   GEMINI_API_KEY=AIzayour_actual_key_here
   ANTHROPIC_API_KEY=sk-ant-your_actual_key_here
   ```
3. **Save the file**
4. **Restart backend server**

### Method 3: Direct File Edit
1. **Create/Edit** `data/api_keys.json`:
   ```json
   {
     "openai": "sk-your_actual_key_here",
     "gemini": "AIzayour_actual_key_here",
     "anthropic": "sk-ant-your_actual_key_here"
   }
   ```
2. **Save the file**
3. **Restart backend server**

## Priority Loading Order

The system checks for API keys in this order:
1. **Saved keys file** (`data/api_keys.json`) - Highest priority
2. **Environment variables** (set at runtime)
3. **.env file** - Lowest priority

## Testing Your Configuration

### 1. Check API Keys Status
```bash
curl http://localhost:8000/api/v1/config/api-keys
```

Expected response:
```json
{
  "api_keys": {
    "openai": "sk-X...123",
    "gemini": "AIza...xyz"
  },
  "configured": ["openai", "gemini"]
}
```

### 2. Test Query with Configured Models
1. Go to **Query tab**
2. Upload a document first (if haven't already)
3. Enter a query
4. Select models that have API keys configured
5. Click "Submit"
6. ✅ Should see responses!

## Cost-Free Testing Option

**For FREE testing without API keys:**
- ❌ Cannot use GPT-4, GPT-3.5, Gemini Pro, or Claude
- ✅ Can still use:
  - Document upload
  - Text chunking
  - Vector embedding (local models)
  - Semantic search
  - Document retrieval

**To test retrieval without LLM queries:**
1. Upload documents
2. Check the database (`data/metadata/rag_system.db`)
3. Test vector search endpoints manually
4. Use API docs: http://localhost:8000/docs

## Recommended Approach for Testing

### Free Tier Option:
1. **Get Google Gemini API** (free tier)
2. Configure only Gemini key
3. Select only "Gemini Pro" when querying
4. Enjoy free testing!

### Full Testing:
1. Get API keys from all three providers
2. Configure all keys
3. Query with multiple models simultaneously
4. Compare responses side-by-side

## Security Notes

- ✅ API keys are stored locally (never sent to cloud)
- ✅ `data/api_keys.json` is in `.gitignore`
- ✅ Keys are masked in UI display
- ⚠️ Keep your keys private
- ⚠️ Don't commit keys to git
- ⚠️ Rotate keys if exposed

## Troubleshooting

### "API key not configured" error
**Solution**: Add API key using one of the methods above

### Keys don't persist after restart
**Check**:
1. `data/api_keys.json` file exists
2. File has correct JSON format
3. File permissions allow reading

### "Invalid API key" error
**Check**:
1. Key copied correctly (no extra spaces)
2. Key is active on provider's platform
3. Billing is set up (for paid providers)

### Free tier rate limits exceeded
**Solution**:
- Wait for rate limit to reset
- Upgrade to paid tier
- Use different provider

## Current System Status

✅ **Persistence**: Fully functional
✅ **Database**: Documents saved
✅ **Vector Search**: Working (no API keys needed)
❌ **LLM Queries**: Requires API keys

## What Works Without API Keys

- ✅ Upload documents (PDF, DOCX, TXT, images, audio)
- ✅ Document persistence
- ✅ Chunking strategies
- ✅ Embedding generation (local models)
- ✅ Vector database indexing
- ✅ Semantic search
- ✅ Document retrieval
- ✅ Settings management
- ✅ API key configuration

## What Requires API Keys

- ❌ Querying with GPT-4
- ❌ Querying with GPT-3.5-Turbo
- ❌ Querying with Gemini Pro
- ❌ Querying with Claude-3-Sonnet
- ❌ Response generation
- ❌ Multi-model comparison
- ❌ Evaluation features

## Next Steps

1. **Choose your preferred provider** (Gemini recommended for free testing)
2. **Get API key** from provider's website
3. **Configure in Settings tab**
4. **Test query** feature
5. **Enjoy multi-model RAG!** 🎉
