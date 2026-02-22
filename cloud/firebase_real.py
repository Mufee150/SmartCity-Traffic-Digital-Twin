"""
Real Firebase Cloud Storage Integration
Connects to actual Firebase Realtime Database and Firestore
"""

import json
import os
from datetime import datetime
import firebase_admin
from firebase_admin import credentials, db, firestore


class RealFirebaseConfig:
    """
    Real Firebase Cloud Integration
    Connects to actual Firebase services
    """
    
    def __init__(self, project_id="traffic-digital-twin"):
        self.project_id = project_id
        self.database_url = None
        self.initialized = False
        self.realtime_db = None
        self.firestore_db = None
        
    def initialize(self, credentials_path):
        """
        Initialize Firebase connection with service account credentials
        
        Args:
            credentials_path: Path to Firebase service account JSON file
        """
        try:
            if not os.path.exists(credentials_path):
                raise FileNotFoundError(f"Credentials file not found: {credentials_path}")
            
            print(f"🔥 Initializing Real Firebase for project: {self.project_id}")
            
            # Initialize Firebase Admin SDK
            cred = credentials.Certificate(credentials_path)
            
            # Check if already initialized
            if not firebase_admin._apps:
                firebase_admin.initialize_app(cred, {
                    'databaseURL': 'https://traffic-digital-twin-dad47-default-rtdb.asia-southeast1.firebasedatabase.app/'
                })
            
            # Get database references
            self.realtime_db = db.reference()
            self.firestore_db = firestore.client()
            
            self.initialized = True
            print(f"✅ Successfully connected to Firebase Cloud!")
            print(f"✅ Realtime Database: https://traffic-digital-twin-dad47-default-rtdb.asia-southeast1.firebasedatabase.app/")
            print(f"✅ Firestore Database: Active")
            return True
            
        except Exception as e:
            print(f"❌ Firebase initialization failed: {e}")
            print(f"⚠️ Make sure you have:")
            print(f"   1. Created a Firebase project at https://console.firebase.google.com")
            print(f"   2. Downloaded the service account key JSON file")
            print(f"   3. Provided the correct path to the credentials file")
            return False
    
    def upload_sensor_data(self, sensor_data):
        """Upload sensor data to Firebase Realtime Database"""
        if not self.initialized:
            print("❌ Firebase not initialized. Call initialize() first.")
            return False
        
        try:
            timestamp = datetime.now().isoformat().replace(':', '-').replace('.', '-')
            sensor_id = sensor_data.get('sensor_id', 'unknown')
            
            # Upload to Realtime Database
            path = f"sensors/{sensor_id}/readings/{timestamp}"
            ref = db.reference(path)
            ref.set(sensor_data)
            
            print(f"✅ Uploaded to Firebase Cloud: {path}")
            return True
            
        except Exception as e:
            print(f"❌ Error uploading data: {e}")
            return False
    
    def upload_batch_data(self, batch_data):
        """Upload multiple sensor readings at once"""
        if not self.initialized:
            print("❌ Firebase not initialized. Call initialize() first.")
            return False
        
        try:
            import time
            
            # Organize data by sensor
            for data in batch_data:
                sensor_id = data.get('sensor_id', 'unknown')
                timestamp = str(int(time.time() * 1000))  # Use millisecond timestamp
                path = f"sensors/{sensor_id}/readings/{timestamp}"
                ref = db.reference(path)
                ref.set(data)
            
            print(f"📊 Batch upload complete: {len(batch_data)} records uploaded to Firebase Cloud")
            return True
            
        except Exception as e:
            print(f"❌ Error uploading batch: {e}")
            return False
    
    def upload_to_firestore(self, collection_name, document_data):
        """Upload data to Firestore (document-based NoSQL)"""
        if not self.initialized:
            print("❌ Firebase not initialized. Call initialize() first.")
            return False
        
        try:
            # Add timestamp
            document_data['timestamp'] = datetime.now()
            
            # Upload to Firestore collection
            doc_ref = self.firestore_db.collection(collection_name).add(document_data)
            print(f"✅ Uploaded to Firestore collection '{collection_name}': {doc_ref[1].id}")
            return True
            
        except Exception as e:
            print(f"❌ Error uploading to Firestore: {e}")
            return False
    
    def get_sensor_data(self, sensor_id, limit=10):
        """Retrieve recent data for a specific sensor from Firebase"""
        if not self.initialized:
            print("❌ Firebase not initialized. Call initialize() first.")
            return None
        
        try:
            path = f"sensors/{sensor_id}/readings"
            ref = db.reference(path)
            data = ref.order_by_key().limit_to_last(limit).get()
            
            if data:
                print(f"📥 Retrieved {len(data)} records from Firebase Cloud for {sensor_id}")
                return data
            else:
                print(f"⚠️ No data found in Firebase for sensor {sensor_id}")
                return {}
                
        except Exception as e:
            print(f"❌ Error retrieving data: {e}")
            return None
    
    def get_all_sensors_data(self):
        """Retrieve data from all sensors"""
        if not self.initialized:
            print("❌ Firebase not initialized. Call initialize() first.")
            return None
        
        try:
            ref = db.reference('sensors')
            data = ref.get()
            if data:
                print(f"📥 Retrieved data from Firebase Cloud for {len(data)} sensors")
                return data
            else:
                print("⚠️ No sensor data found in Firebase")
                return {}
                
        except Exception as e:
            print(f"❌ Error retrieving all sensors data: {e}")
            return None
    
    def query_firestore(self, collection_name, limit=100):
        """Query Firestore collection"""
        if not self.initialized:
            print("❌ Firebase not initialized. Call initialize() first.")
            return None
        
        try:
            docs = self.firestore_db.collection(collection_name).limit(limit).stream()
            results = []
            for doc in docs:
                results.append(doc.to_dict())
            
            print(f"📥 Retrieved {len(results)} documents from Firestore '{collection_name}'")
            return results
            
        except Exception as e:
            print(f"❌ Error querying Firestore: {e}")
            return []
    
    def get_statistics(self):
        """Get statistics about stored data from Firebase"""
        if not self.initialized:
            print("❌ Firebase not initialized. Call initialize() first.")
            return None
        
        try:
            sensors_data = self.get_all_sensors_data()
            if not sensors_data:
                return {
                    "total_sensors": 0,
                    "total_readings": 0,
                    "sensors": {}
                }
            
            stats = {
                "total_sensors": len(sensors_data),
                "total_readings": 0,
                "sensors": {}
            }
            
            for sensor_id, sensor_info in sensors_data.items():
                if 'readings' in sensor_info:
                    reading_count = len(sensor_info['readings'])
                    stats["total_readings"] += reading_count
                    stats["sensors"][sensor_id] = {
                        "reading_count": reading_count
                    }
            
            return stats
            
        except Exception as e:
            print(f"❌ Error getting statistics: {e}")
            return None


def main():
    """Demonstration of Real Firebase integration"""
    print("🔥 Real Firebase Cloud Integration Demo\n")
    
    # Path to your Firebase credentials
    credentials_path = "firebase-credentials.json"
    
    # Initialize Firebase
    firebase = RealFirebaseConfig(project_id="traffic-digital-twin")
    
    if not firebase.initialize(credentials_path):
        print("\n⚠️ Could not connect to Firebase. Please set up credentials first.")
        print("\n📋 Setup Instructions:")
        print("1. Go to https://console.firebase.google.com")
        print("2. Create a new project (or select existing)")
        print("3. Go to Project Settings > Service Accounts")
        print("4. Click 'Generate new private key'")
        print("5. Save the JSON file as 'firebase-credentials.json' in the cloud/ folder")
        return
    
    # Sample sensor data
    sample_data = [
        {
            "sensor_id": "S001",
            "location": "Main Street",
            "vehicle_count": 45,
            "average_speed": 55.5,
            "congestion_level": "medium",
            "timestamp": datetime.now().isoformat()
        },
        {
            "sensor_id": "S002",
            "location": "Park Avenue",
            "vehicle_count": 78,
            "average_speed": 32.1,
            "congestion_level": "high",
            "timestamp": datetime.now().isoformat()
        }
    ]
    
    # Upload data to Firebase Cloud
    print("\n📤 Uploading sensor data to Firebase Cloud...")
    firebase.upload_batch_data(sample_data)
    
    # Upload to Firestore as well
    print("\n📤 Uploading to Firestore...")
    for data in sample_data:
        firebase.upload_to_firestore("traffic_data", data)
    
    # Retrieve data from cloud
    print("\n📥 Retrieving data from Firebase Cloud...")
    data = firebase.get_sensor_data("S001", limit=5)
    
    # Get statistics
    print("\n📊 Database Statistics from Firebase Cloud:")
    stats = firebase.get_statistics()
    if stats:
        print(json.dumps(stats, indent=2))
    
    print("\n✅ Demo complete! Data is now stored in Firebase Cloud!")


if __name__ == "__main__":
    main()
