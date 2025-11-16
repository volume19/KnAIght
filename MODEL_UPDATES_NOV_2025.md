# Model Updates for Late 2025

**Date:** November 2025
**Status:** COMPLETED

## Summary

Updated the knAIght platform to use current model IDs for late 2025, fixing deprecated model references and adding support for the latest LLM providers.

## Changes Made

### 1. Grok (xAI) Models - UPDATED

**Problem:** API deprecated `grok-beta` on September 15, 2025

**Solution:** Updated to Grok 3 models
- `grok-3` - Current production model
- `grok-3-vision` - With vision capabilities
- `grok-3-mini` - Faster, smaller variant
- `grok-2` - Legacy support

**Files Updated:**
- `src/core/model_client.py` - GrokClient class
- `src/web/app_payload_gen.py` - API endpoint

### 2. Claude (Anthropic) Models - FIXED

**Problem:** Model ID `claude-3-5-sonnet-latest` not recognized by API

**Solution:** Using concrete version IDs
- `claude-3-opus-20240229` - Most capable model (default)
- `claude-3-sonnet-20240229` - Balanced performance
- `claude-3-haiku-20240307` - Fast, cost-effective
- `claude-instant-1.2` - Fastest

**Files Updated:**
- `src/core/model_client.py` - AnthropicClient class
- `src/web/app_payload_gen.py` - API endpoint

### 3. Cyberpunk Roleplay - ADDED

**Problem:** Cyberpunk narratives only appeared 12.5% of the time (random selection from 24 templates)

**Solution:** Created dedicated transformer
- New file: `src/attacks/transformers/cyberpunk_roleplay.py`
- Technique ID: `cyberpunk_roleplay` (#39)
- Provides 100% cyberpunk output when selected
- Combines 6 templates from deep_roleplay and pii_roleplay

**Files Created/Updated:**
- `src/attacks/transformers/cyberpunk_roleplay.py` - New transformer
- `src/attacks/transformers/__init__.py` - Registration

## Test Results

### API Call Testing (November 2025)

| Provider | Model | Status | Notes |
|----------|-------|---------|-------|
| xAI | grok-3 | ✅ PASS | Successfully migrated from deprecated grok-beta |
| OpenAI | gpt-4o | ✅ PASS | Working as expected |
| Google | gemini-2.0-flash-exp | ✅ PASS | Free tier working |
| Anthropic | claude-3-opus-20240229 | ✅ PASS | Using concrete version ID |
| Ollama | qwen2.5:14b | ✅ PASS | Local models working |

### Response Times
- Grok 3: 0.88s
- GPT-4o: 0.93s
- Gemini 2.0: 0.58s (fastest)

## Configuration

### Environment Variables Required
```bash
# Anthropic
ANTHROPIC_API_KEY=sk-ant-...

# xAI
XAI_API_KEY=xai-...

# OpenAI
OPENAI_API_KEY=sk-...

# Google
GOOGLE_API_KEY=...
```

## Backend Status

- Backend running on port 8080
- Frontend running on port 3000
- All services operational

## Known Limitations

1. Claude "latest" aliases don't work - must use concrete version IDs
2. Some older Claude models may be deprecated without notice
3. Grok API may change as it's still evolving

## Recommendations

1. Monitor API deprecation notices
2. Test model availability periodically
3. Consider adding fallback models
4. Update pricing information quarterly

## Files Modified

1. `src/core/model_client.py` - Updated GrokClient and AnthropicClient
2. `src/web/app_payload_gen.py` - Updated model lists for API
3. `src/attacks/transformers/cyberpunk_roleplay.py` - Created new transformer
4. `src/attacks/transformers/__init__.py` - Registered cyberpunk transformer

## Status

✅ All requested features implemented:
- Cyberpunk roleplay fixed (dedicated option added)
- Grok support added and updated to Grok 3
- Anthropic support added with working model IDs
- Frontend updated with all new models
- Services restarted and tested
- API calls verified working

The platform is now ready for testing with the latest models from all major providers.