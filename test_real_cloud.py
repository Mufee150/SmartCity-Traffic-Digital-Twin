"""
Test Real Firebase Cloud Connection
Run this AFTER you paste fresh credentials
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cloud.firebase_real import RealFirebaseConfig
from datetime import datetime

print("=" * 70)
print("🔥 TESTING REAL FIREBASE CLOUD CONNECTION")
print("=" * 70)

# Initialize
firebase = RealFirebaseConfig(project_id="traffic-digital-twin")
credentials_path = 'cloud/firebase-credentials.json'

print(f"\n📁 Using credentials: {credentials_path}")

# Try to connect
if firebase.initialize(credentials_path):
    print("\n✅ CONNECTION SUCCESSFUL!")
    
    # Test write
    print("\n📤 Testing data upload...")
    test_data = {
        "sensor_id": "TEST001",
        "message": "Hello from Real Firebase Cloud!",
        "timestamp": datetime.now().isoformat(),
        "vehicle_count": 99,
        "test": True
    }
    
    if firebase.upload_sensor_data(test_data):
        print("✅ Data uploaded successfully to Firebase Cloud!")
        
        # Test read
        print("\n📥 Testing data retrieval...")
        data = firebase.get_sensor_data("TEST001", limit=1)
        if data:
            print("✅ Data retrieved successfully from Firebase Cloud!")
            print(f"📊 Retrieved data: {data}")
            
            print("\n" + "=" * 70)
            print("🎉 FIREBASE CLOUD IS WORKING!")
            print("=" * 70)
            print("\n🌐 View your data at:")
            print("https://console.firebase.google.com/project/traffic-digital-twin-dad47/database/traffic-digital-twin-dad47-default-rtdb/data")
            print("\nYou should see: sensors → TEST001 → readings")
            print("\n✅ Your dashboard is now connected to REAL FIREBASE CLOUD!")
            print("=" * 70)
        else:
            print("⚠️ Could not retrieve data")
    else:
        print("❌ Upload failed")
else:
    print("\n❌ CONNECTION FAILED!")
    print("\n💡 Next steps:")
    print("1. Go to Firebase Console")
    print("2. Generate NEW private key")
    print("3. Copy contents to cloud/firebase-credentials.json")
    print("4. Run this test again")
