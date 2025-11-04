#!/usr/bin/env python3
import os
import sys
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables from .env file
load_dotenv()

# Configure the API key
api_key = os.getenv('GEMINI_API_KEY')
if not api_key:
    print("Error: GEMINI_API_KEY not found in .env file.")
    sys.exit(1)

genai.configure(api_key=api_key)

print("Fetching available models for your API key...\n")

# List all models and check their supported methods
for m in genai.list_models():
  # Check if the 'generateContent' method is supported
  if 'generateContent' in m.supported_generation_methods:
    print(f"Model found: {m.name}")

print("\nFinished.")