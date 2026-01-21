#!/usr/bin/env python3
"""
Demo script to show the structure and usage of DeepSeek OCR application
This script doesn't require an API key - it just demonstrates the interface
"""

import os
import sys

def demo_application():
    """Demonstrate the DeepSeek OCR application structure"""
    
    print("=" * 70)
    print("DeepSeek OCR Test Application - Demo")
    print("=" * 70)
    print()
    
    print("📋 Application Overview")
    print("-" * 70)
    print("This mini application tests DeepSeek OCR capabilities by:")
    print("  • Accepting an image file as input")
    print("  • Sending it to DeepSeek API for OCR processing")
    print("  • Extracting and displaying all text from the image")
    print()
    
    print("📁 Project Structure")
    print("-" * 70)
    print("  deepseek_ocr.py       - Main application script")
    print("  requirements.txt      - Python dependencies")
    print("  .env.example          - API key configuration template")
    print("  sample_image.png      - Sample image for testing")
    print("  README.md             - Complete documentation")
    print()
    
    print("🔧 Setup Instructions")
    print("-" * 70)
    print("  1. Install dependencies:")
    print("     $ pip install -r requirements.txt")
    print()
    print("  2. Configure API key:")
    print("     $ cp .env.example .env")
    print("     $ nano .env  # Edit and add your DeepSeek API key")
    print()
    print("  3. Run the application:")
    print("     $ python deepseek_ocr.py sample_image.png")
    print()
    
    print("🎯 Example Usage")
    print("-" * 70)
    print("  # Test with the included sample image:")
    print("  $ python deepseek_ocr.py sample_image.png")
    print()
    print("  # Test with your own image:")
    print("  $ python deepseek_ocr.py /path/to/your/image.jpg")
    print()
    
    print("✅ Supported Image Formats")
    print("-" * 70)
    print("  • JPEG (.jpg, .jpeg)")
    print("  • PNG (.png)")
    print("  • GIF (.gif)")
    print("  • WebP (.webp)")
    print()
    
    print("📦 Dependencies")
    print("-" * 70)
    if os.path.exists("requirements.txt"):
        with open("requirements.txt", "r") as f:
            print("  " + "\n  ".join(f.read().strip().split("\n")))
    print()
    
    print("🔑 Getting a DeepSeek API Key")
    print("-" * 70)
    print("  1. Visit: https://platform.deepseek.com")
    print("  2. Sign up or log in to your account")
    print("  3. Navigate to API Keys section")
    print("  4. Create a new API key")
    print("  5. Copy the key to your .env file")
    print()
    
    print("=" * 70)
    print("To run the actual OCR application, use:")
    print("  python deepseek_ocr.py <image_path>")
    print("=" * 70)

if __name__ == "__main__":
    demo_application()
