#!/usr/bin/env python3
"""
Test script for the Portfolio AI Chatbot
This script tests the basic functionality of the chatbot system
"""

import requests
import json
import time

def test_chatbot():
    """Test the chatbot API endpoints"""
    base_url = "http://localhost:5000"
    
    print("🤖 Testing Portfolio AI Chatbot")
    print("=" * 40)
    
    # Test 1: Check if server is running
    print("\n1. Testing server connection...")
    try:
        response = requests.get(base_url, timeout=5)
        if response.status_code == 200:
            print("✅ Server is running")
        else:
            print(f"❌ Server returned status code: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"❌ Server connection failed: {e}")
        print("Make sure to start the Flask app first: python app.py")
        return False
    
    # Test 2: Test chat endpoint
    print("\n2. Testing chat functionality...")
    test_messages = [
        "What are your skills?",
        "Tell me about your projects",
        "What is your education background?",
        "What services do you offer?",
        "How can I contact you?"
    ]
    
    session_id = f"test_session_{int(time.time())}"
    
    for i, message in enumerate(test_messages, 1):
        print(f"\n   Test {i}: '{message}'")
        try:
            response = requests.post(
                f"{base_url}/api/chat",
                json={
                    "message": message,
                    "session_id": session_id
                },
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                print(f"   ✅ Response: {data['response'][:100]}...")
            else:
                print(f"   ❌ Error: {response.status_code} - {response.text}")
                
        except requests.exceptions.RequestException as e:
            print(f"   ❌ Request failed: {e}")
    
    # Test 3: Test chat history
    print("\n3. Testing chat history...")
    try:
        response = requests.get(f"{base_url}/api/chat/history/{session_id}")
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Retrieved {len(data['history'])} chat messages")
        else:
            print(f"❌ Error retrieving history: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"❌ History request failed: {e}")
    
    # Test 4: Test off-topic question
    print("\n4. Testing off-topic question handling...")
    try:
        response = requests.post(
            f"{base_url}/api/chat",
            json={
                "message": "What's the weather like today?",
                "session_id": session_id
            },
            timeout=30
        )
        
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Off-topic response: {data['response'][:100]}...")
        else:
            print(f"❌ Error: {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"❌ Off-topic test failed: {e}")
    
    print("\n" + "=" * 40)
    print("🎉 Chatbot testing completed!")
    print("\nTo use the chatbot:")
    print("1. Open your browser")
    print("2. Go to http://localhost:5000")
    print("3. Scroll down to the 'AI Assistant' section")
    print("4. Start chatting!")

if __name__ == "__main__":
    test_chatbot()
