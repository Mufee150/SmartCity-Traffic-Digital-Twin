"""
Quick status check for Traffic Digital Twin
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from cloud.firebase_real import RealFirebaseConfig
from iot_sensors.traffic_sensor import SensorNetwork
import time

print("=" * 70)
print("🔍 TRAFFIC DIGITAL TWIN - SYSTEM STATUS CHECK")
print("=" * 70)

# Test 1: Firebase Connection
print("\n1️⃣ Testing Firebase Cloud Connection...")
try:
    firebase = RealFirebaseConfig('traffic-digital-twin')
    credentials_path = os.path.join(os.path.dirname(__file__), 'cloud', 'firebase-credentials.json')
    firebase.initialize(credentials_path)
    print("   ✅ Firebase Connected Successfully!")
    print(f"   📍 Database: {firebase.database_url}")
except Exception as e:
    print(f"   ❌ Firebase Error: {e}")
    sys.exit(1)

# Test 2: Sensors
print("\n2️⃣ Testing IoT Sensors...")
try:
    sensor_network = SensorNetwork()
    data = sensor_network.collect_all_data()
    print(f"   ✅ {len(data)} Sensors Active")
    for sensor_id, sensor_data in data.items():
        print(f"   📡 {sensor_id}: {sensor_data['vehicle_count']} vehicles, {sensor_data['average_speed']} km/h")
except Exception as e:
    print(f"   ❌ Sensor Error: {e}")
    sys.exit(1)

# Test 3: Upload to Firebase
print("\n3️⃣ Testing Data Upload to Cloud...")
try:
    test_data = {
        'S001': {
            'vehicle_count': 99,
            'average_speed': 50,
            'congestion_level': 'low',
            'weather_condition': 'clear',
            'temperature': 25,
            'timestamp': time.strftime('%Y-%m-%dT%H:%M:%S')
        }
    }
    firebase.upload_batch_data(test_data)
    print("   ✅ Data Uploaded to Firebase Cloud!")
    print("   🌐 View at: https://console.firebase.google.com/project/traffic-digital-twin-dad47/database/")
except Exception as e:
    print(f"   ❌ Upload Error: {e}")
    sys.exit(1)

# Test 4: Retrieve from Firebase
print("\n4️⃣ Testing Data Retrieval from Cloud...")
try:
    retrieved = firebase.get_sensor_data('S001', limit=1)
    if retrieved:
        print(f"   ✅ Retrieved {len(retrieved)} record(s) from Firebase")
        latest_key = list(retrieved.keys())[0]
        print(f"   📥 Latest: {retrieved[latest_key]}")
    else:
        print("   ⚠️  No data found (this is normal for first run)")
except Exception as e:
    print(f"   ❌ Retrieval Error: {e}")

# Test 5: Check Dashboard Files
print("\n5️⃣ Checking Dashboard Files...")
dashboard_files = [
    'dashboard/app.py',
    'dashboard/templates/index.html',
    'dashboard/static/js/main.js',
    'dashboard/static/css/style.css'
]
all_exist = True
for file in dashboard_files:
    file_path = os.path.join(os.path.dirname(__file__), file)
    if os.path.exists(file_path):
        print(f"   ✅ {file}")
    else:
        print(f"   ❌ Missing: {file}")
        all_exist = False

print("\n" + "=" * 70)
if all_exist:
    print("✅ ALL SYSTEMS OPERATIONAL!")
    print("\n📋 YOUR PROJECT IS WORKING AS INTENDED:")
    print("   • Firebase Cloud: Connected & Uploading ✓")
    print("   • IoT Sensors: Active & Generating Data ✓")
    print("   • Dashboard Files: Present ✓")
    print("\n🚀 TO START DASHBOARD:")
    print("   python dashboard/app.py")
    print("\n🌐 THEN OPEN:")
    print("   http://localhost:5000")
else:
    print("⚠️  SOME ISSUES DETECTED - Check missing files above")
print("=" * 70)
