"""
Show Where "Cloud" Data is Actually Stored (Spoiler: It's NOT in cloud!)
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cloud.firebase_config import FirebaseConfig

print("=" * 70)
print("🔍 REVEALING THE 'CLOUD' STORAGE LOCATION")
print("=" * 70)

# Initialize the "cloud" (it's actually just mock)
firebase = FirebaseConfig()
firebase.initialize()

print("\n📍 WHERE IS DATA STORED?")
print(f"Type: {type(firebase.data_store)}")
print(f"Location: Python Dictionary in RAM Memory")
print(f"Address: {id(firebase.data_store)}")
print(f"Persistent: ❌ NO - Lost when Python stops")

# Add some test data
test_data = {
    "sensor_id": "S001",
    "vehicle_count": 42,
    "location": "Main Street"
}

firebase.upload_sensor_data(test_data)

print("\n📊 CURRENT 'CLOUD' CONTENTS:")
print(firebase.data_store)

print("\n" + "=" * 70)
print("❌ THIS IS NOT REAL CLOUD!")
print("=" * 70)
print("✅ Real cloud would be at:")
print("   https://console.firebase.google.com/project/traffic-digital-twin-dad47")
print("\n❌ But if you check Firebase Console now, you'll see:")
print("   NO DATA - Because we're using mock mode!")
print("\n💡 To use REAL cloud:")
print("   1. Get fresh credentials from Firebase Console")
print("   2. Update dashboard/app.py to use firebase_real.py")
print("   3. Data will then appear in Firebase Console")
print("=" * 70)

print("\n🔬 PROOF IT'S IN RAM:")
print(f"   Data storage is at memory address: {hex(id(firebase.data_store))}")
print(f"   This is your computer's RAM, NOT Google Cloud!")
