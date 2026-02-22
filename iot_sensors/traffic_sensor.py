"""
Traffic Sensor - IoT Data Collection
Simulates traffic sensors collecting real-time data from intersections
"""

import random
import time
from datetime import datetime
import json


class TrafficSensor:
    def __init__(self, sensor_id, location, latitude, longitude):
        self.sensor_id = sensor_id
        self.location = location
        self.latitude = latitude
        self.longitude = longitude
        self.status = "active"
    
    def collect_data(self):
        """
        Simulate traffic sensor data collection
        Returns a dictionary with traffic metrics
        """
        data = {
            "sensor_id": self.sensor_id,
            "location": self.location,
            "latitude": self.latitude,
            "longitude": self.longitude,
            "timestamp": datetime.now().isoformat(),
            "vehicle_count": random.randint(0, 100),
            "average_speed": round(random.uniform(10, 80), 2),
            "congestion_level": random.choice(["low", "medium", "high"]),
            "weather_condition": random.choice(["clear", "rain", "fog"]),
            "temperature": round(random.uniform(15, 35), 1),
            "status": self.status
        }
        return data
    
    def get_sensor_info(self):
        """Return sensor metadata"""
        return {
            "sensor_id": self.sensor_id,
            "location": self.location,
            "coordinates": {
                "latitude": self.latitude,
                "longitude": self.longitude
            },
            "status": self.status
        }


class SensorNetwork:
    def __init__(self):
        self.sensors = []
    
    def add_sensor(self, sensor):
        """Add a sensor to the network"""
        self.sensors.append(sensor)
        print(f"Sensor {sensor.sensor_id} added at {sensor.location}")
    
    def collect_all_data(self):
        """Collect data from all sensors in the network"""
        all_data = {}
        for sensor in self.sensors:
            data = sensor.collect_data()
            all_data[sensor.sensor_id] = data
        return all_data
    
    def display_data(self, data):
        """Display collected data in a formatted way"""
        for sensor_data in data:
            print(f"\n{'='*60}")
            print(f"Sensor ID: {sensor_data['sensor_id']}")
            print(f"Location: {sensor_data['location']}")
            print(f"Timestamp: {sensor_data['timestamp']}")
            print(f"Vehicle Count: {sensor_data['vehicle_count']}")
            print(f"Average Speed: {sensor_data['average_speed']} km/h")
            print(f"Congestion Level: {sensor_data['congestion_level']}")
            print(f"Weather: {sensor_data['weather_condition']}")
            print(f"Temperature: {sensor_data['temperature']}°C")
            print(f"{'='*60}")


def main():
    """Main function to demonstrate sensor network"""
    print("🚦 Traffic Digital Twin - IoT Sensor Network Starting...\n")
    
    # Create sensor network
    network = SensorNetwork()
    
    # Add sensors at different locations
    sensor1 = TrafficSensor("S001", "Main Street & 1st Ave", 40.7128, -74.0060)
    sensor2 = TrafficSensor("S002", "Park Avenue & 5th St", 40.7589, -73.9851)
    sensor3 = TrafficSensor("S003", "Broadway & 42nd St", 40.7580, -73.9855)
    sensor4 = TrafficSensor("S004", "Highway 101 North", 40.7305, -73.9350)
    
    network.add_sensor(sensor1)
    network.add_sensor(sensor2)
    network.add_sensor(sensor3)
    network.add_sensor(sensor4)
    
    print("\n📊 Starting data collection...\n")
    
    # Collect data in a loop
    try:
        for i in range(3):  # Collect 3 rounds of data
            print(f"\n--- Round {i+1} ---")
            data = network.collect_all_data()
            network.display_data(data)
            
            # Save to JSON file
            with open('traffic_data.json', 'w') as f:
                json.dump(data, f, indent=2)
            
            print(f"\n✅ Data saved to traffic_data.json")
            
            if i < 2:  # Don't wait after last round
                print("\n⏳ Waiting 5 seconds for next collection...")
                time.sleep(5)
    
    except KeyboardInterrupt:
        print("\n\n⚠️ Data collection stopped by user")


if __name__ == "__main__":
    main()
