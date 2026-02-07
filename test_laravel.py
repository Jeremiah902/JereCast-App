import requests
import json

print("Testing Laravel API connection...")
print("=" * 50)

url = "http://localhost:8000/api/register"
test_data = {
    "name": "Android Test User",
    "email": "android_test@example.com",
    "password": "password123",
    "password_confirmation": "password123",
    "channel_name": "androidchannel"
}

try:
    response = requests.post(url, json=test_data, headers={
        "Content-Type": "application/json",
        "Accept": "application/json"
    }, timeout=10)
    
    print(f"Status Code: {response.status_code}")
    
    if response.status_code in [200, 201]:
        data = response.json()
        print("✓ API Response:")
        print(json.dumps(data, indent=2))
        
        if data.get("success"):
            print("\n✓ Registration successful via API!")
            print(f"Token received: {data['data']['token'][:30]}...")
        else:
            print(f"\n⚠ API message: {data.get('message')}")
            if data.get("errors"):
                print("Errors:", json.dumps(data["errors"], indent=2))
    else:
        print(f"✗ HTTP Error: {response.status_code}")
        print(f"Response: {response.text[:200]}")
        
except requests.exceptions.ConnectionError:
    print("✗ Cannot connect to Laravel API at http://localhost:8000")
    print("\nMake sure Laravel is running:")
    print("1. cd to your Laravel project")
    print("2. Run: php artisan serve")
    print("3. Check it's running on http://localhost:8000")
except Exception as e:
    print(f"✗ Error: {type(e).__name__}: {e}")
