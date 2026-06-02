# Gemini Image Generation Models

> Last updated: 2026-03-19
> Aligned with Google's March 2026 API state

## Available Models

### gemini-3.1-flash-image-preview — Nano Banana 2 (DEFAULT)
| Property | Value |
|----------|-------|
| **Model ID** | `gemini-3.1-flash-image-preview` |
| **Tier** | Nano Banana 2 (Flash) |
| **Status** | Preview — **Active, recommended default** |
| **Speed** | Fast — optimized for high-volume use |
| **Aspect Ratios** | All 14 ratios including extreme: 1:4, 4:1, 1:8, 8:1 |
| **Max Resolution** | Up to 4096×4096 (4K tier) |
| **Input Tokens** | 131,072 |
| **Features** | Google Search grounding, thinking levels, image-only output, extreme aspect ratios |
| **Rate Limits (Free)** | ~5-15 RPM / ~20-500 RPD |
| **Output Tokens** | ~1,290 output tokens per image |
| **Best For** | All standard production generation and editing |

### gemini-2.5-flash-image — Nano Banana (Original)
| Property | Value |
|----------|-------|
| **Model ID** | `gemini-2.5-flash-image` |
| **Tier** | Nano Banana (Flash, original generation) |
| **Status** | GA — **Active** |
| **Speed** | Fast |
| **Aspect Ratios** | 1:1, 16:9, 9:16, 4:3, 3:4, 2:3, 3:2, 4:5, 5:4, 21:9 (10 ratios) |
| **Max Resolution** | Up to 1024×1024 (1K tier) |
| **Input Tokens** | 32,768 |
| **Best For** | Free-tier users, budget-conscious high-volume workflows |
| **Cost** | ~$0.039/image at 1K |

## ⛔ DEPRECATED — gemini-3-pro-image-preview

Shut down by Google on March 9, 2026. Do not use. Migration: use `gemini-3.1-flash-image-preview`.

## Domain-to-Model Routing

| Domain Mode | Recommended Model | Reason |
|---|---|---|
| Cinema, Landscape, Abstract | Nano Banana 2 | Thinking mode improves complex compositions |
| Product, Portrait | Nano Banana 2 | 2K/4K resolution for fidelity |
| UI, Infographic | Nano Banana 2 | Search grounding for factual diagrams |
| Logo | Nano Banana 2 | Text rendering improvements in 3.1 |
| Free tier / budget | Nano Banana (original) | $0.039/image, still excellent |

## Resolution Defaults by Domain

| Domain | Default `imageSize` | Rationale |
|--------|-------------------|-----------|
| Portrait, Product, Logo | `2K` | Fine detail and text fidelity |
| Cinema, Landscape | `2K` + widescreen ratio | Atmospheric depth |
| UI, Infographic | `1K` | Structured output doesn't benefit from 4K |
| Quick draft / preview | `512` (Nano Banana 2 only) | Rapid iteration |
| Print / high fidelity | `4K` | Maximum resolution |

## Aspect Ratios

| Ratio | Orientation | NB2 (3.1 Flash) | NB (2.5 Flash) |
|-------|-------------|:----------------:|:--------------:|
| `1:1` | Square | ✅ | ✅ |
| `16:9` | Landscape | ✅ | ✅ |
| `9:16` | Portrait | ✅ | ✅ |
| `4:3` | Landscape | ✅ | ✅ |
| `3:4` | Portrait | ✅ | ✅ |
| `2:3` | Portrait | ✅ | ✅ |
| `3:2` | Landscape | ✅ | ✅ |
| `4:5` | Portrait | ✅ | ✅ |
| `5:4` | Landscape | ✅ | ✅ |
| `21:9` | Ultra-wide | ✅ | ✅ |
| `1:4` | Tall strip | ✅ | ❌ |
| `4:1` | Wide strip | ✅ | ❌ |
| `1:8` | Extreme tall | ✅ | ❌ |
| `8:1` | Extreme wide | ✅ | ❌ |

## Resolution Tiers

| `imageSize` Value | Pixel Range | Model Availability |
|-------------------|-------------|-------------------|
| `512` | Up to 512×512 | Nano Banana 2 only |
| `1K` | Up to 1024×1024 | All models |
| `2K` | Up to 2048×2048 | Nano Banana 2 only |
| `4K` | Up to 4096×4096 | Nano Banana 2 only |

**IMPORTANT:** `imageSize` MUST be UPPERCASE — `"2k"` fails silently.

## API Configuration

### Endpoint
```
https://generativelanguage.googleapis.com/v1beta/models/{model-id}:generateContent
```

### Required Parameters
```json
{
  "contents": [{"parts": [{"text": "your prompt here"}]}],
  "generationConfig": {
    "responseModalities": ["TEXT", "IMAGE"],
    "imageConfig": {
      "aspectRatio": "16:9",
      "imageSize": "2K"
    }
  }
}
```

### Image-Only Output
```json
{
  "generationConfig": {
    "responseModalities": ["IMAGE"]
  }
}
```

### Thinking Level
```json
{
  "generationConfig": {
    "thinkingConfig": {
      "thinkingLevel": "medium"
    }
  }
}
```
Levels: `minimal`, `low`, `medium`, `high`

### Google Search Grounding
```json
{
  "tools": [{"googleSearch": {}}]
}
```

## Rate Limits

| Tier | RPM | RPD |
|------|-----|-----|
| Free | ~5-15 | ~20-500 |
| Tier 1 (billing enabled) | 150-300 | 1,500-10,000 |
| Tier 2 ($250+ spend) | 1,000+ | Unlimited |

## Pricing

| Model | Resolution | Cost per Image |
|-------|-----------|---------------|
| NB2 (3.1 Flash) | 1K | ~$0.067 |
| NB2 (3.1 Flash) | 2K | ~$0.134 |
| NB2 (3.1 Flash) | 4K | ~$0.268 |
| NB (2.5 Flash) | 1K | ~$0.039 |
| Batch API | Any | 50% discount |

## Safety Filters

| `finishReason` | Meaning | Retryable? |
|----------------|---------|:----------:|
| `STOP` | Successful generation | N/A |
| `IMAGE_SAFETY` | Output blocked by safety filter | Rephrase prompt |
| `PROHIBITED_CONTENT` | Content policy violation | No |
| `SAFETY` | General safety block | Rephrase prompt |
| `RECITATION` | Detected copyrighted content | Rephrase prompt |

## Key Limitations
- No video generation (image only)
- No transparent backgrounds
- Text rendering: keep under 25 characters
- Generates ONE image per API call — no batch parameter
- No negative prompt parameter — use semantic reframing
- `imageSize` MUST be uppercase
