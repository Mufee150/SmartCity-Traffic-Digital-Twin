"""
Traffic Digital Twin - Web Dashboard
Flask application serving real-time traffic data and predictions
"""

from flask import Flask, render_template, jsonify
import sys
import os
import json
from datetime import datetime

# Add parent directory to path to import our modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from iot_sensors.traffic_sensor import TrafficSensor, SensorNetwork
# SWITCH BETWEEN MOCK AND REAL FIREBASE:
# Mock mode (no real cloud):
# from cloud.firebase_config import FirebaseConfig
# Real Firebase Cloud:
from cloud.firebase_real import RealFirebaseConfig as FirebaseConfig
from ml.lstm_model import TrafficLSTMModel

app = Flask(__name__)

# Initialize components
sensor_network = SensorNetwork()
firebase = FirebaseConfig(project_id="traffic-digital-twin")
ml_model = TrafficLSTMModel(sequence_length=10)

# Initialize sensors
sensor1 = TrafficSensor("S001", "Main Street & 1st Ave", 40.7128, -74.0060)
sensor2 = TrafficSensor("S002", "Park Avenue & 5th St", 40.7589, -73.9851)
sensor3 = TrafficSensor("S003", "Broadway & 42nd St", 40.7580, -73.9855)
sensor4 = TrafficSensor("S004", "Highway 101 North", 40.7305, -73.9350)

sensor_network.add_sensor(sensor1)
sensor_network.add_sensor(sensor2)
sensor_network.add_sensor(sensor3)
sensor_network.add_sensor(sensor4)

# Initialize Firebase with real cloud credentials
credentials_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'cloud', 'firebase-credentials.json')
firebase.initialize(credentials_path)

# Historical data storage
historical_data = []


@app.route('/')
def index():
    """Render the main dashboard"""
    return render_template('index.html')


@app.route('/api/sensors')
def get_sensors():
    """Get list of all sensors"""
    sensors_info = []
    for sensor in sensor_network.sensors:
        sensors_info.append(sensor.get_sensor_info())
    return jsonify(sensors_info)


@app.route('/api/current-data')
def get_current_data():
    """Get current traffic data from all sensors"""
    data = sensor_network.collect_all_data()
    
    # Store in historical data (convert dict values to list)
    for sensor_id, sensor_data in data.items():
        historical_data.append(sensor_data)
    
    # Keep only last 100 readings
    if len(historical_data) > 100:
        historical_data[:] = historical_data[-100:]
    
    # Upload to Firebase cloud
    firebase.upload_batch_data(data)
    
    # Convert dictionary to list for frontend (JavaScript expects array)
    data_list = list(data.values())
    
    return jsonify(data_list)


@app.route('/api/predictions')
def get_predictions():
    """Get ML predictions for traffic"""
    try:
        # Use recent historical data for prediction
        if len(historical_data) >= 15:
            recent_data = historical_data[-15:]
            
            # Train model if not already trained
            if not ml_model.model_trained and len(historical_data) >= 20:
                ml_model.train(historical_data, epochs=5)
            
            # Make prediction
            if ml_model.model_trained:
                prediction = ml_model.predict(recent_data)
                return jsonify(prediction)
            else:
                return jsonify({"message": "Model training in progress..."})
        else:
            return jsonify({"message": "Collecting data for predictions..."})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/api/statistics')
def get_statistics():
    """Get overall traffic statistics"""
    if not historical_data:
        return jsonify({
            "total_readings": 0,
            "total_vehicles": 0,
            "average_speed": 0,
            "congestion_distribution": {},
            "active_sensors": len(sensor_network.sensors),
            "last_updated": datetime.now().isoformat()
        })
    
    # Calculate statistics
    total_vehicles = sum(d['vehicle_count'] for d in historical_data)
    avg_speed = sum(d['average_speed'] for d in historical_data) / len(historical_data)
    
    congestion_counts = {}
    for d in historical_data:
        level = d['congestion_level']
        congestion_counts[level] = congestion_counts.get(level, 0) + 1
    
    stats = {
        "total_readings": len(historical_data),
        "total_vehicles": total_vehicles,
        "average_speed": round(avg_speed, 2),
        "congestion_distribution": congestion_counts,
        "active_sensors": len(sensor_network.sensors),
        "last_updated": datetime.now().isoformat()
    }
    
    return jsonify(stats)


@app.route('/api/historical')
def get_historical():
    """Get historical data for charts"""
    # Return last 50 data points
    recent = historical_data[-50:] if len(historical_data) > 50 else historical_data
    return jsonify(recent)


@app.route('/api/train-model')
def train_model():
    """Manually trigger model training"""
    try:
        if len(historical_data) >= 20:
            result = ml_model.train(historical_data, epochs=5)
            if result:
                return jsonify({"status": "success", "message": "Model trained successfully"})
            else:
                return jsonify({"status": "error", "message": "Training failed"}), 500
        else:
            return jsonify({"status": "error", "message": "Insufficient data for training"}), 400
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500


if __name__ == '__main__':
    print("🚦 Starting Traffic Digital Twin Dashboard...")
    print("📊 Dashboard will be available at: http://localhost:5000")
    print("🔄 Real-time data updates enabled")
    print("\nPress Ctrl+C to stop the server\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
