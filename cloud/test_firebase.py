"""
Simple Firebase Realtime Database Test
"""

import firebase_admin
from firebase_admin import credentials, db
import json

# Initialize Firebase
cred = credentials.Certificate('firebase-credentials.json')
firebase_admin.initialize_app(cred, {
    'databaseURL': 'https://traffic-digital-twin-dad47-default-rtdb.asia-southeast1.firebasedatabase.app/'
})

print("🔥 Testing Firebase Realtime Database Connection...\n")

try:
    # Simple write test
    ref = db.reference('test')
    ref.set({
        'message': 'Hello from Traffic Digital Twin!',
        'timestamp': 'test_timestamp',
        'status': 'connected'
    })
    print("✅ Write successful!")
    
    # Simple read test
    data = ref.get()
    print("✅ Read successful!")
    print(f"📊 Data from Firebase: {json.dumps(data, indent=2)}")
    
    # Write sensor data
    sensor_ref = db.reference('sensors/S001')
    sensor_ref.set({
        'sensor_id': 'S001',
        'location': 'Main Street',
        'vehicle_count': 42,
        'status': 'active'
    })
    print("\n✅ Sensor data written successfully!")
    
    # Read sensor data
    sensor_data = sensor_ref.get()
    print(f"📊 Sensor data: {json.dumps(sensor_data, indent=2)}")
    
    print("\n🎉 Firebase Cloud is working perfectly!")
    print("🌐 View your data at:")
    print("https://console.firebase.google.com/project/traffic-digital-twin-dad47/database/traffic-digital-twin-dad47-default-rtdb/data")
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    print("\n💡 Try generating a NEW service account key from Firebase Console")
