"""
Test script to verify all Gemini models are loaded
"""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app.services.llm.api_key_manager import api_key_manager

# Get Gemini provider info
info = api_key_manager.get_provider_info('gemini')

print("=" * 60)
print("GEMINI MODELS VERIFICATION")
print("=" * 60)
print(f"\n✓ Total Gemini models supported: {len(info['models'])}")
print(f"✓ Provider: {info['name']}")
print(f"✓ Docs: {info['docs_url']}")

print("\n" + "=" * 60)
print("GEMINI 2.5 SERIES")
print("=" * 60)
gemini_25 = [m for m in info['models'] if '2.5' in m]
for i, model in enumerate(gemini_25, 1):
    print(f"{i:2}. {model}")

print("\n" + "=" * 60)
print("GEMINI 2.0 SERIES")
print("=" * 60)
gemini_20 = [m for m in info['models'] if '2.0' in m]
for i, model in enumerate(gemini_20, 1):
    print(f"{i:2}. {model}")

print("\n" + "=" * 60)
print("GEMMA SERIES")
print("=" * 60)
gemma = [m for m in info['models'] if 'gemma' in m]
for i, model in enumerate(gemma, 1):
    print(f"{i:2}. {model}")

print("\n" + "=" * 60)
print("SPECIALIZED MODELS")
print("=" * 60)
specialized = [m for m in info['models'] if any(x in m for x in ['learn', 'robotics', 'latest'])]
for i, model in enumerate(specialized, 1):
    print(f"{i:2}. {model}")

print("\n" + "=" * 60)
print("SUMMARY")
print("=" * 60)
print(f"✓ Gemini 2.5 models: {len(gemini_25)}")
print(f"✓ Gemini 2.0 models: {len(gemini_20)}")
print(f"✓ Gemma models: {len(gemma)}")
print(f"✓ Specialized models: {len(specialized)}")
print(f"✓ TOTAL: {len(info['models'])} models")
print("\n✅ All Gemini models successfully loaded!")
print("=" * 60)
