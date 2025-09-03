#!/usr/bin/env python3
"""
Test script to verify OpenAI API key and model access
"""

import os
from dotenv import load_dotenv
from openai import OpenAI

def test_openai_access():
    """Test OpenAI API access and model availability"""
    
    # Load environment variables
    load_dotenv()
    
    # Check if API key is set
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("❌ OPENAI_API_KEY environment variable is not set")
        return False
    
    print(f"✅ API Key found: {api_key[:8]}...{api_key[-4:]}")
    
    # Test OpenAI client
    try:
        client = OpenAI(api_key=api_key)
        
        # Test with gpt-3.5-turbo (most accessible)
        print("\n🧪 Testing gpt-3.5-turbo...")
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "Hello"}],
            max_tokens=10
        )
        print("✅ gpt-3.5-turbo: Working")
        
        # Test with gpt-4o-mini
        print("\n🧪 Testing gpt-4o-mini...")
        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": "Hello"}],
                max_tokens=10
            )
            print("✅ gpt-4o-mini: Working")
        except Exception as e:
            print(f"❌ gpt-4o-mini: {e}")
        
        # Test with gpt-4
        print("\n🧪 Testing gpt-4...")
        try:
            response = client.chat.completions.create(
                model="gpt-4",
                messages=[{"role": "user", "content": "Hello"}],
                max_tokens=10
            )
            print("✅ gpt-4: Working")
        except Exception as e:
            print(f"❌ gpt-4: {e}")
            
        return True
        
    except Exception as e:
        print(f"❌ OpenAI API error: {e}")
        return False

if __name__ == "__main__":
    print("🔍 Testing OpenAI API Access...")
    print("=" * 50)
    
    success = test_openai_access()
    
    print("\n" + "=" * 50)
    if success:
        print("🎉 OpenAI API test completed successfully!")
    else:
        print("💥 OpenAI API test failed!")
        print("\n💡 Troubleshooting tips:")
        print("1. Check if your API key is correct")
        print("2. Verify your OpenAI account has credits")
        print("3. Check if your account has access to the models you're trying to use")
        print("4. Try regenerating your API key")
