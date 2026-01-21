#!/usr/bin/env python3
"""
Mini application pour tester DeepSeek OCR
"""

import os
import base64
import sys
from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def encode_image_to_base64(image_path):
    """Encode image to base64 string with size validation"""
    # Check file size (limit to 10MB)
    max_size = 10 * 1024 * 1024  # 10MB in bytes
    file_size = os.path.getsize(image_path)
    if file_size > max_size:
        raise ValueError(f"Image file too large: {file_size / (1024*1024):.1f}MB. Maximum size is 10MB.")
    
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')

def ocr_with_deepseek(image_path, api_key=None):
    """
    Perform OCR on an image using DeepSeek API
    
    Args:
        image_path: Path to the image file
        api_key: DeepSeek API key (optional, will use env var if not provided)
    
    Returns:
        Extracted text from the image
    """
    if api_key is None:
        api_key = os.getenv("DEEPSEEK_API_KEY")
    
    if not api_key:
        raise ValueError("DEEPSEEK_API_KEY not found. Please set it in .env file or pass as parameter.")
    
    # Initialize OpenAI client with DeepSeek endpoint
    client = OpenAI(
        api_key=api_key,
        base_url="https://api.deepseek.com"
    )
    
    # Encode image to base64
    base64_image = encode_image_to_base64(image_path)
    
    # Determine image mime type
    file_extension = Path(image_path).suffix.lower()
    mime_type_map = {
        '.jpg': 'image/jpeg',
        '.jpeg': 'image/jpeg',
        '.png': 'image/png',
        '.gif': 'image/gif',
        '.webp': 'image/webp'
    }
    mime_type = mime_type_map.get(file_extension, 'image/jpeg')
    
    # Create the API request
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": "Extract all text from this image. Provide only the extracted text, preserving the layout as much as possible."
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:{mime_type};base64,{base64_image}"
                        }
                    }
                ]
            }
        ],
        temperature=0.0
    )
    
    # Validate response
    if not response.choices or len(response.choices) == 0:
        raise ValueError("No response received from DeepSeek API")
    
    return response.choices[0].message.content

def main():
    """Main function to run OCR test"""
    print("=" * 60)
    print("DeepSeek OCR Test Application")
    print("=" * 60)
    print()
    
    # Check if image path is provided
    if len(sys.argv) < 2:
        print("Usage: python deepseek_ocr.py <image_path>")
        print("Example: python deepseek_ocr.py sample_image.png")
        sys.exit(1)
    
    image_path = sys.argv[1]
    
    # Validate and resolve the path
    try:
        image_path = os.path.abspath(image_path)
        # Ensure it's a file (not a directory)
        if not os.path.isfile(image_path):
            print(f"Error: '{image_path}' is not a valid file.")
            sys.exit(1)
        # Validate file extension
        valid_extensions = {'.jpg', '.jpeg', '.png', '.gif', '.webp'}
        if Path(image_path).suffix.lower() not in valid_extensions:
            print(f"Error: Unsupported file format. Supported formats: {', '.join(valid_extensions)}")
            sys.exit(1)
    except Exception as e:
        print(f"Error: Invalid file path - {str(e)}")
        sys.exit(1)
    
    # Check if image exists
    if not os.path.exists(image_path):
        print(f"Error: Image file '{image_path}' not found.")
        sys.exit(1)
    
    print(f"Processing image: {image_path}")
    print("-" * 60)
    
    try:
        # Perform OCR
        extracted_text = ocr_with_deepseek(image_path)
        
        print("\nExtracted Text:")
        print("=" * 60)
        print(extracted_text)
        print("=" * 60)
        print("\n✓ OCR completed successfully!")
        
    except Exception as e:
        print(f"\n✗ Error during OCR: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
