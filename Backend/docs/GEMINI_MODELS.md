# Google Gemini Models Reference

## Overview
Your RAG system now supports **all available Google Gemini models**, including the latest 2.5 and 2.0 series, specialized models, and the Gemma family.

## Supported Models (47+ Models)

### 🚀 Gemini 2.5 Series (Latest & Most Advanced)

#### **Production Models**
- `gemini-2.5-pro` - Most capable Gemini model, best reasoning
- `gemini-2.5-flash` - Fast and efficient, great for most tasks
- `gemini-2.5-flash-lite` - Ultra-fast, cost-effective

#### **Preview/Experimental Models**
- `gemini-2.5-pro-preview-03-25` - Early preview of 2.5 Pro
- `gemini-2.5-pro-preview-05-06` - May 6th preview
- `gemini-2.5-pro-preview-06-05` - June 5th preview
- `gemini-2.5-flash-preview-05-20` - May 20th flash preview
- `gemini-2.5-flash-lite-preview-06-17` - June 17th lite preview
- `gemini-2.5-flash-preview-09-2025` - September 2025 flash
- `gemini-2.5-flash-lite-preview-09-2025` - September 2025 lite

#### **Specialized 2.5 Models**
- `gemini-2.5-flash-image-preview` - Image generation (preview)
- `gemini-2.5-flash-image` - Image generation (stable)
- `gemini-2.5-flash-preview-tts` - Text-to-speech preview
- `gemini-2.5-pro-preview-tts` - Pro TTS preview
- `gemini-2.5-computer-use-preview-10-2025` - Computer interaction

### ⚡ Gemini 2.0 Series (Fast & Efficient)

#### **Production Models**
- `gemini-2.0-flash` - Fast general-purpose model
- `gemini-2.0-flash-001` - Stable flash version
- `gemini-2.0-flash-lite` - Ultra-fast lite version
- `gemini-2.0-flash-lite-001` - Stable lite version

#### **Experimental Models**
- `gemini-2.0-flash-exp` - Experimental flash
- `gemini-2.0-pro-exp` - Experimental pro
- `gemini-2.0-pro-exp-02-05` - Feb 5th pro experiment
- `gemini-exp-1206` - December 6th experiment

#### **Specialized 2.0 Models**
- `gemini-2.0-flash-exp-image-generation` - Image generation (exp)
- `gemini-2.0-flash-preview-image-generation` - Image gen preview
- `gemini-2.0-flash-thinking-exp` - Reasoning-focused (latest)
- `gemini-2.0-flash-thinking-exp-01-21` - Jan 21st thinking
- `gemini-2.0-flash-thinking-exp-1219` - Dec 19th thinking
- `gemini-2.0-flash-lite-preview-02-05` - Feb 5th lite preview
- `gemini-2.0-flash-lite-preview` - General lite preview

### 🎯 Latest Aliases (Always Updated)
- `gemini-flash-latest` - Latest flash model (auto-updates)
- `gemini-flash-lite-latest` - Latest lite model (auto-updates)
- `gemini-pro-latest` - Latest pro model (auto-updates)

### 🎓 Specialized Models

#### **LearnLM (Educational AI)**
- `learnlm-2.0-flash-experimental` - AI tutor optimized for learning

#### **Robotics**
- `gemini-robotics-er-1.5-preview` - Embodied AI for robotics

### 🔹 Gemma Series (Open-Weight Models)

#### **Gemma 3 Series**
- `gemma-3-1b-it` - 1B parameter instruction-tuned
- `gemma-3-4b-it` - 4B parameter instruction-tuned
- `gemma-3-12b-it` - 12B parameter instruction-tuned
- `gemma-3-27b-it` - 27B parameter instruction-tuned

#### **Gemma 3n Series (Efficient)**
- `gemma-3n-e4b-it` - Efficient 4B variant
- `gemma-3n-e2b-it` - Efficient 2B variant

### 📜 Legacy Models (Still Supported)
- `gemini-pro` - Original Gemini Pro
- `gemini-pro-vision` - Multimodal Gemini Pro

## Model Selection Guide

### 🎯 Which Model Should I Use?

#### **For General Queries (Recommended)**
```json
{
  "model": "gemini-2.5-flash",
  "reason": "Best balance of speed, quality, and cost"
}
```

#### **For Complex Reasoning**
```json
{
  "model": "gemini-2.5-pro",
  "reason": "Most capable, best for complex analysis"
}
```

#### **For Maximum Speed**
```json
{
  "model": "gemini-2.5-flash-lite",
  "reason": "Ultra-fast, great for simple queries"
}
```

#### **For Image Generation**
```json
{
  "model": "gemini-2.5-flash-image",
  "reason": "Generates images from text"
}
```

#### **For Educational Content**
```json
{
  "model": "learnlm-2.0-flash-experimental",
  "reason": "Optimized for teaching and learning"
}
```

#### **For Experimental Features**
```json
{
  "model": "gemini-2.0-flash-thinking-exp",
  "reason": "Advanced reasoning with chain-of-thought"
}
```

## Usage Examples

### Example 1: Using Latest Gemini 2.5 Flash
```bash
POST /generation/query
{
  "query": "Explain quantum computing",
  "model": "gemini-2.5-flash"
}
```

### Example 2: Using Thinking Model
```bash
POST /generation/query
{
  "query": "Solve this complex math problem step by step",
  "model": "gemini-2.0-flash-thinking-exp"
}
```

### Example 3: Using Pro for Complex Analysis
```bash
POST /generation/query
{
  "query": "Analyze this research paper and provide insights",
  "model": "gemini-2.5-pro"
}
```

### Example 4: Using LearnLM for Education
```bash
POST /generation/query
{
  "query": "Teach me about photosynthesis",
  "model": "learnlm-2.0-flash-experimental"
}
```

### Example 5: Using Lite for Quick Answers
```bash
POST /generation/query
{
  "query": "What's the capital of France?",
  "model": "gemini-2.5-flash-lite"
}
```

## Model Naming Convention

### Understanding the Names

**Format:** `gemini-{version}-{variant}-{specialization}-{date/version}`

**Components:**
- **Version:** 2.5, 2.0, 1.5 (higher = newer)
- **Variant:** pro, flash, flash-lite
  - `pro` = Most capable, slower, higher cost
  - `flash` = Fast, balanced
  - `flash-lite` = Fastest, lowest cost
- **Specialization:** thinking, image, tts, robotics, etc.
- **Date/Version:** preview dates or version numbers

**Examples:**
- `gemini-2.5-flash` = Version 2.5, Flash variant, Production
- `gemini-2.0-flash-thinking-exp` = Version 2.0, Flash, Thinking, Experimental
- `gemini-2.5-pro-preview-06-05` = Version 2.5, Pro, Preview from June 5th

## Model Capabilities

| Model Type | Speed | Quality | Cost | Best For |
|-----------|-------|---------|------|----------|
| 2.5 Pro | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | 💰💰💰 | Complex reasoning, analysis |
| 2.5 Flash | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | 💰💰 | General queries, balanced |
| 2.5 Flash Lite | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | 💰 | Quick answers, high volume |
| 2.0 Thinking | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | 💰💰💰 | Step-by-step reasoning |
| LearnLM | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | 💰💰 | Education, tutorials |
| Gemma 3-27b | ⭐⭐⭐ | ⭐⭐⭐⭐ | 💰 | On-device, privacy |

## Free Tier Limits

**All Gemini models on free tier:**
- **Rate Limit:** 60 requests per minute
- **Daily Quota:** Generous (varies by model)
- **No Credit Card Required:** ✅

**Get your FREE API key:**
https://makersuite.google.com/app/apikey

## Model-Specific Notes

### 🌟 Recommended Models

**For Production:**
- `gemini-2.5-flash` - Best overall
- `gemini-flash-latest` - Always latest stable

**For Experimentation:**
- `gemini-2.0-flash-thinking-exp` - Advanced reasoning
- `gemini-2.5-computer-use-preview-10-2025` - Future capabilities

**For Cost Optimization:**
- `gemini-2.5-flash-lite` - Lowest cost, fast
- `gemma-3-4b-it` - Ultra-low cost, on-device

### ⚠️ Preview/Experimental Models

Models with `preview`, `exp`, or date suffixes are:
- May change behavior
- Could be deprecated
- Best for testing new features
- Not recommended for production

### 🔄 Latest Aliases

Using `*-latest` models ensures you always get:
- Most recent stable version
- Latest improvements
- Automatic updates
- No code changes needed

## How to Switch Models

### In Your Code:
```python
# Change model in query
response = await query_system(
    query="Your question",
    model="gemini-2.5-flash"  # Change this
)
```

### Via API:
```bash
# Just change the model parameter
curl -X POST http://localhost:8000/generation/query \
  -H "Content-Type: application/json" \
  -d '{
    "query": "Your question",
    "model": "gemini-2.5-pro"
  }'
```

### Via Frontend:
1. Go to Settings
2. Select "Model"
3. Choose from dropdown
4. Models auto-populated from API

## Performance Tips

### 1. Model Selection Strategy
```
Simple Query → flash-lite
Normal Query → flash
Complex Query → pro
Reasoning Task → thinking-exp
```

### 2. Cost Optimization
```
Development → flash-lite (cheap, fast)
Testing → flash (balanced)
Production → flash or pro (quality)
```

### 3. Speed Optimization
```
Batch Queries → flash-lite (parallel processing)
Real-time Chat → flash (responsive)
Analysis → pro (quality over speed)
```

## Troubleshooting

### Model Not Found Error
```
Error: models/gemini-xyz not found
```
**Solution:** Check model name spelling and availability

### Rate Limit Exceeded
```
Error: ResourceExhausted
```
**Solution:** Use flash-lite for high-volume, or add delays

### Quota Exceeded
```
Error: Quota exceeded
```
**Solution:** Wait for quota reset or upgrade plan

## Model Updates

Google regularly releases new Gemini models. This system automatically supports:
- ✅ All current models
- ✅ Future models (auto-detected)
- ✅ Model aliases (always latest)

**Check for new models:**
```bash
GET /config/providers
# Returns all supported models
```

## Best Practices

1. **Start with flash** - Good default for most tasks
2. **Use latest aliases** - Automatic updates
3. **Test with lite** - Fast iteration
4. **Production with stable** - Avoid preview models
5. **Monitor usage** - Track token consumption
6. **Switch strategically** - Match model to task

## Summary

**47+ Gemini models supported** including:
- ✅ Latest 2.5 series (most advanced)
- ✅ Fast 2.0 series (speed optimized)
- ✅ Specialized models (thinking, image, TTS)
- ✅ Educational LearnLM
- ✅ Robotics models
- ✅ Open-weight Gemma family
- ✅ Legacy models (backward compatible)

**All accessible with ONE API key!** 🎉

Get started: https://makersuite.google.com/app/apikey
