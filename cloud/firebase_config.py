"""
Firebase Configuration
Cloud storage and real-time database integration for Traffic Digital Twin
"""

import json
import os
from datetime import datetime


class FirebaseConfig:
    """
    Firebase configuration and integration
    Note: This is a mock implementation. In production, use firebase-admin SDK
    """
    
    def __init__(self, project_id="traffic-digital-twin"):
        self.project_id = project_id
        self.database_url = f"https://{project_id}.firebaseio.com"
        self.storage_bucket = f"{project_id}.appspot.com"
        self.initialized = False
        self.data_store = {}  # Mock local storage
        
    def initialize(self, credentials_path=None):
        """
        Initialize Firebase connection
        In production, provide path to service account JSON
        """
        print(f"🔥 Initializing Firebase for project: {self.project_id}")
        
        # Mock initialization
        if credentials_path and os.path.exists(credentials_path):
            print(f"✅ Credentials loaded from {credentials_path}")
        else:
            print("⚠️ Running in mock mode - no credentials provided")
        
        self.initialized = True
        print(f"✅ Connected to database: {self.database_url}")
        return True
    
    def upload_sensor_data(self, sensor_data):
        """Upload sensor data to Firebase Realtime Database"""
        if not self.initialized:
            print("❌ Firebase not initialized. Call initialize() first.")
            return False
        
        try:
            timestamp = datetime.now().isoformat()
            sensor_id = sensor_data.get('sensor_id', 'unknown')
            
            # Mock database path: /sensors/{sensor_id}/readings/{timestamp}
            path = f"sensors/{sensor_id}/readings/{timestamp}"
            
            # Store in mock database
            if sensor_id not in self.data_store:
                self.data_store[sensor_id] = []
            
            self.data_store[sensor_id].append({
                'timestamp': timestamp,
                'data': sensor_data
            })
            
            print(f"✅ Uploaded data from {sensor_id} to {path}")
            return True
            
        except Exception as e:
            print(f"❌ Error uploading data: {e}")
            return False
    
    def upload_batch_data(self, batch_data):
        """Upload multiple sensor readings at once"""
        if not self.initialized:
            print("❌ Firebase not initialized. Call initialize() first.")
            return False
        
        success_count = 0
        for data in batch_data:
            if self.upload_sensor_data(data):
                success_count += 1
        
        print(f"📊 Batch upload complete: {success_count}/{len(batch_data)} successful")
        return success_count == len(batch_data)
    
    def get_sensor_data(self, sensor_id, limit=10):
        """Retrieve recent data for a specific sensor"""
        if not self.initialized:
            print("❌ Firebase not initialized. Call initialize() first.")
            return None
        
        if sensor_id in self.data_store:
            data = self.data_store[sensor_id][-limit:]
            print(f"📥 Retrieved {len(data)} records for {sensor_id}")
            return data
        else:
            print(f"⚠️ No data found for sensor {sensor_id}")
            return []
    
    def get_all_sensors_data(self):
        """Retrieve data from all sensors"""
        if not self.initialized:
            print("❌ Firebase not initialized. Call initialize() first.")
            return None
        
        print(f"📥 Retrieved data from {len(self.data_store)} sensors")
        return self.data_store
    
    def export_to_json(self, filename="firebase_export.json"):
        """Export all data to JSON file"""
        try:
            with open(filename, 'w') as f:
                json.dump(self.data_store, f, indent=2)
            print(f"💾 Data exported to {filename}")
            return True
        except Exception as e:
            print(f"❌ Error exporting data: {e}")
            return False
    
    def get_statistics(self):
        """Get statistics about stored data"""
        stats = {
            "total_sensors": len(self.data_store),
            "total_readings": sum(len(readings) for readings in self.data_store.values()),
            "sensors": {}
        }
        
        for sensor_id, readings in self.data_store.items():
            stats["sensors"][sensor_id] = {
                "reading_count": len(readings),
                "latest_timestamp": readings[-1]['timestamp'] if readings else None
            }
        
        return stats


def main():
    """Demonstration of Firebase integration"""
    print("🔥 Firebase Cloud Integration Demo\n")
    
    # Initialize Firebase
    firebase = FirebaseConfig(project_id="traffic-digital-twin")
    firebase.initialize()
    
    # Sample sensor data
    sample_data = [
        {
            "sensor_id": "S001",
            "location": "Main Street",
            "vehicle_count": 45,
            "average_speed": 55.5,
            "congestion_level": "medium"
        },
        {
            "sensor_id": "S002",
            "location": "Park Avenue",
            "vehicle_count": 78,
            "average_speed": 32.1,
            "congestion_level": "high"
        }
    ]
    
    # Upload data
    print("\n📤 Uploading sensor data...")
    firebase.upload_batch_data(sample_data)
    
    # Retrieve data
    print("\n📥 Retrieving data for S001...")
    data = firebase.get_sensor_data("S001")
    
    # Get statistics
    print("\n📊 Database Statistics:")
    stats = firebase.get_statistics()
    print(json.dumps(stats, indent=2))
    
    # Export data
    print("\n💾 Exporting data...")
    firebase.export_to_json()


if __name__ == "__main__":
    main()
