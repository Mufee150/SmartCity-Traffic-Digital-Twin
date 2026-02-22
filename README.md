# 🚦 Traffic Digital Twin

A comprehensive digital twin system for smart city traffic management, integrating IoT sensors, cloud storage, and machine learning predictions.

## 🌟 Features

- **Real-time Traffic Monitoring**: Simulates IoT sensors collecting traffic data from multiple intersections
- **Cloud Integration**: Firebase integration for data storage and real-time database management
- **ML Predictions**: LSTM-based machine learning model for traffic pattern prediction
- **Congestion Analysis**: Automatic congestion level detection and analysis
- **Weather Impact**: Considers weather conditions in traffic analysis

## 📁 Project Structure

```
Traffic_Digital_Twin/
│
├── iot_sensors/
│   └── traffic_sensor.py      # IoT sensor simulation and data collection
│
├── cloud/
│   └── firebase_config.py     # Firebase cloud storage integration
│
├── ml/
│   └── lstm_model.py          # LSTM traffic prediction model
│
└── README.md                  # Project documentation
```

## 🚀 Getting Started

### Prerequisites

```bash
pip install numpy
```

For production Firebase integration:
```bash
pip install firebase-admin
```

### Running the Components

#### 1. IoT Sensors - Traffic Data Collection

```bash
cd iot_sensors
python traffic_sensor.py
```

This will:
- Create a network of 4 traffic sensors
- Collect data from different intersections
- Display real-time traffic metrics
- Save data to `traffic_data.json`

#### 2. Cloud Integration - Firebase

```bash
cd cloud
python firebase_config.py
```

This will:
- Initialize Firebase connection (mock mode)
- Upload sensor data to cloud database
- Retrieve and display stored data
- Export data to JSON

#### 3. ML Model - Traffic Prediction

```bash
cd ml
python lstm_model.py
```

This will:
- Train LSTM model on traffic data
- Generate traffic predictions
- Evaluate model performance
- Save trained model

## 📊 Data Flow

1. **IoT Sensors** collect real-time traffic data (vehicle count, speed, congestion)
2. **Cloud Storage** receives and stores data from all sensors
3. **ML Model** analyzes historical data and predicts future traffic patterns
4. **Dashboard** (future) visualizes current and predicted traffic conditions

## 🔧 Configuration

### Sensor Configuration

Edit sensor locations and parameters in `traffic_sensor.py`:
```python
sensor = TrafficSensor("S001", "Main Street & 1st Ave", 40.7128, -74.0060)
```

### Firebase Configuration

For production use, add your Firebase credentials:
```python
firebase.initialize(credentials_path="path/to/serviceAccountKey.json")
```

### Model Configuration

Adjust LSTM parameters in `lstm_model.py`:
```python
model = TrafficLSTMModel(sequence_length=10)
model.train(data, epochs=20)
```

## 📈 Sample Output

### Sensor Data
```json
{
  "sensor_id": "S001",
  "location": "Main Street & 1st Ave",
  "vehicle_count": 45,
  "average_speed": 55.5,
  "congestion_level": "medium",
  "weather_condition": "clear",
  "temperature": 22.5
}
```

### Prediction Output
```json
{
  "timestamp": "2026-01-12T14:30:00",
  "predicted_vehicle_count": 52,
  "predicted_average_speed": 48.3,
  "predicted_congestion_level": "high",
  "confidence_score": 0.89
}
```

## 🛠️ Future Enhancements

- [ ] Real-time dashboard with visualization
- [ ] Integration with actual IoT devices
- [ ] Production Firebase deployment
- [ ] Advanced deep learning models (GRU, Transformer)
- [ ] Mobile app for traffic alerts
- [ ] Integration with city traffic control systems
- [ ] Multi-city support
- [ ] API endpoints for external applications

## 📝 License

This project is for educational and demonstration purposes.

## 🤝 Contributing

Contributions are welcome! Feel free to submit issues and enhancement requests.

## 📧 Contact

For questions and support, please open an issue in the repository.

---

**Built with ❤️ for Smart City Innovation**
