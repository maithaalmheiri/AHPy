#!/usr/bin/env python3
"""
Banana Claude — Gemini image generation via REST API.
Fallback when MCP is unavailable.

Usage:
  python generate.py --prompt "..." [--aspect 16:9] [--size 2K] [--model gemini-3.1-flash-image-preview]
                     [--thinking minimal|low|medium|high] [--image-only] [--api-key KEY]
"""

import argparse
import base64
import json
import os
import sys
import time
import urllib.request
import urllib.error
from datetime import datetime
from pathlib import Path

DEFAULT_MODEL = "gemini-3.1-flash-image-preview"
API_BASE = "https://generativelanguage.googleapis.com/v1beta/models"


def build_request(prompt, aspect_ratio, image_size, thinking_level, image_only):
    modalities = ["IMAGE"] if image_only else ["TEXT", "IMAGE"]
    body = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "responseModalities": modalities,
            "imageConfig": {
                "aspectRatio": aspect_ratio,
                "imageSize": image_size,  # MUST be uppercase
            },
        },
    }
    if thinking_level:
        body["generationConfig"]["thinkingConfig"] = {"thinkingLevel": thinking_level}
    return body


def call_api(model, api_key, body, max_retries=4):
    url = f"{API_BASE}/{model}:generateContent?key={api_key}"
    data = json.dumps(body).encode("utf-8")
    headers = {"Content-Type": "application/json"}

    delay = 2
    for attempt in range(max_retries + 1):
        try:
            req = urllib.request.Request(url, data=data, headers=headers, method="POST")
            with urllib.request.urlopen(req) as resp:
                return json.loads(resp.read())
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < max_retries:
                time.sleep(delay)
                delay *= 2
                continue
            body_text = e.read().decode("utf-8", errors="replace")
            err = {"error": f"HTTP {e.code}", "detail": body_text}
            print(json.dumps(err), file=sys.stderr)
            sys.exit(1)
        except urllib.error.URLError as e:
            err = {"error": "Network error", "detail": str(e)}
            print(json.dumps(err), file=sys.stderr)
            sys.exit(1)
    print(json.dumps({"error": "Rate limit exceeded after retries"}), file=sys.stderr)
    sys.exit(1)


def extract_image(response):
    candidates = response.get("candidates", [])
    if not candidates:
        return None, response.get("promptFeedback", {}).get("blockReason", "NO_CANDIDATES")

    candidate = candidates[0]
    finish_reason = candidate.get("finishReason", "UNKNOWN")
    if finish_reason != "STOP":
        return None, finish_reason

    for part in candidate.get("content", {}).get("parts", []):
        inline = part.get("inlineData", {})
        if inline.get("mimeType", "").startswith("image/"):
            return base64.b64decode(inline["data"]), None

    return None, "NO_IMAGE_IN_RESPONSE"


def save_image(image_bytes):
    out_dir = Path.home() / "Documents" / "banana-generated"
    out_dir.mkdir(parents=True, exist_ok=True)
    filename = out_dir / f"banana_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    filename.write_bytes(image_bytes)
    return str(filename)


def main():
    parser = argparse.ArgumentParser(description="Banana Claude — Gemini image generation")
    parser.add_argument("--prompt", required=True, help="Image generation prompt")
    parser.add_argument("--aspect", default="1:1", help="Aspect ratio (default: 1:1)")
    parser.add_argument("--size", default="2K", help="Image size: 512, 1K, 2K, 4K (default: 2K)")
    parser.add_argument("--model", default=DEFAULT_MODEL, help="Gemini model ID")
    parser.add_argument("--thinking", choices=["minimal", "low", "medium", "high"], help="Thinking level")
    parser.add_argument("--image-only", action="store_true", help="Suppress text response")
    parser.add_argument("--api-key", help="Google AI API key (or set GOOGLE_AI_API_KEY env var)")
    args = parser.parse_args()

    api_key = args.api_key or os.environ.get("GOOGLE_AI_API_KEY") or os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print(json.dumps({"error": "No API key. Set GOOGLE_AI_API_KEY or pass --api-key"}), file=sys.stderr)
        sys.exit(1)

    body = build_request(args.prompt, args.aspect, args.size, args.thinking, args.image_only)
    response = call_api(args.model, api_key, body)
    image_bytes, error = extract_image(response)

    if error:
        print(json.dumps({"error": error, "hint": "Rephrase the prompt if IMAGE_SAFETY; wait if 429"}), file=sys.stderr)
        sys.exit(1)

    path = save_image(image_bytes)
    print(json.dumps({"success": True, "path": path, "model": args.model, "size": args.size, "aspect": args.aspect}))


if __name__ == "__main__":
    main()
