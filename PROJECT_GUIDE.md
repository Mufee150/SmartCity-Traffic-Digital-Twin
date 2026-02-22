# 🏙️ Traffic Digital Twin - Complete Guide

## 📋 Project Overview

This is an **AI-Powered Smart City Traffic Management System** that monitors, predicts, and visualizes traffic patterns in real-time using IoT sensors, cloud storage, and machine learning.

---

## 🎯 What Does This System Do?

### Real-Time Traffic Monitoring
- **4 IoT sensors** deployed across the city collect traffic data every 5 seconds
- Data includes: vehicle counts, speeds, congestion levels, weather conditions
- All data is uploaded to **Google Firebase Cloud** (Asia-Southeast region)

### AI-Powered Predictions
- **LSTM Neural Network** analyzes historical traffic patterns
- Predicts future traffic conditions
- Helps city planners make data-driven decisions

### Live Dashboard
- Web-based interface at http://localhost:5000
- Real-time charts and visualizations
- Statistics, predictions, and sensor health monitoring

---

## 🏗️ System Architecture

```
┌──────────────────────────────────────────────────────────────────┐
│                    TRAFFIC DIGITAL TWIN WORKFLOW                  │
└──────────────────────────────────────────────────────────────────┘

Step 1: IoT Sensors Generate Data (Every 5 seconds)
┌─────────────────────────────────────────────────────────┐
│ Sensor S001 (Main Street & 1st Ave)                     │
│ Sensor S002 (Park Avenue & 5th St)                      │
│ Sensor S003 (Broadway & 42nd St)                        │
│ Sensor S004 (Highway 101 North)                         │
│                                                          │
│ Each collects:                                           │
│ • vehicle_count: 0-100 vehicles                          │
│ • average_speed: 10-80 km/h                              │
│ • congestion_level: low/medium/high                      │
│ • weather_condition: clear/rainy/foggy/snowy             │
│ • temperature: °C                                        │
└─────────────────────────────────────────────────────────┘
                        ↓
Step 2: Dashboard Processes & Uploads to Cloud
┌─────────────────────────────────────────────────────────┐
│ Flask Backend (dashboard/app.py)                        │
│ • Collects data from all sensors                        │
│ • Uploads to Firebase Cloud via HTTPS                   │
│ • Serves API endpoints to browser                       │
└─────────────────────────────────────────────────────────┘
                        ↓
Step 3: Data Stored in Firebase Cloud
┌─────────────────────────────────────────────────────────┐
│ Firebase Realtime Database                              │
│ URL: https://traffic-digital-twin-dad47...              │
│                                                          │
│ Structure:                                               │
│ sensors/                                                 │
│   └── S001/                                              │
│       └── readings/                                      │
│           └── 2026-01-19T10-10-12/                       │
│               ├── vehicle_count: 45                      │
│               ├── average_speed: 35                      │
│               ├── congestion_level: "medium"             │
│               ├── weather_condition: "clear"             │
│               └── temperature: 22                        │
└─────────────────────────────────────────────────────────┘
                        ↓
Step 4: ML Model Analyzes & Predicts
┌─────────────────────────────────────────────────────────┐
│ LSTM Neural Network (ml/lstm_model.py)                  │
│ • Learns from historical traffic patterns               │
│ • Predicts future vehicle counts & speeds               │
│ • Forecasts congestion levels                           │
└─────────────────────────────────────────────────────────┘
                        ↓
Step 5: Browser Displays Everything
┌─────────────────────────────────────────────────────────┐
│ Web Dashboard (http://localhost:5000)                   │
│ • Live traffic statistics cards                         │
│ • Real-time charts (traffic flow, congestion)           │
│ • AI predictions                                         │
│ • Sensor status panels                                  │
│ • Auto-refreshes every 5 seconds                        │
└─────────────────────────────────────────────────────────┘
```

---

## 📂 Project Structure

```
Traffic_Digital_Twin/
├── iot_sensors/              # IoT Sensor Simulation
│   └── traffic_sensor.py     # 4 sensors generating traffic data
│
├── cloud/                    # Cloud Integration
│   ├── firebase_real.py      # Real Firebase Cloud connection
│   ├── firebase_config.py    # Mock Firebase (for testing)
│   └── firebase-credentials.json  # Google Cloud credentials
│
├── ml/                       # Machine Learning
│   └── lstm_model.py         # LSTM AI for traffic prediction
│
├── dashboard/                # Web Dashboard
│   ├── app.py                # Flask backend server
│   ├── templates/
│   │   └── index.html        # Dashboard HTML
│   ├── static/
│   │   ├── css/style.css     # Dashboard styling
│   │   └── js/main.js        # Real-time updates & charts
│
├── requirements.txt          # Python dependencies
├── test_real_cloud.py        # Test Firebase connection
└── PROJECT_GUIDE.md          # This file
```

---

## 🚀 How to Use the System

### 1. Start the Dashboard
```bash
cd Traffic_Digital_Twin
python dashboard/app.py
```

**Output:**
```
✅ Successfully connected to Firebase Cloud!
✅ Realtime Database: https://traffic-digital-twin-dad47...
🚦 Starting Traffic Digital Twin Dashboard...
📊 Dashboard will be available at: http://localhost:5000
```

### 2. Open Your Browser
Navigate to: **http://localhost:5000**

You'll see:
- **Statistics Cards** at the top showing total vehicles, average speed, congestion status
- **Traffic Flow Chart** showing vehicle counts over time
- **Congestion Distribution** pie chart
- **AI Predictions** for future traffic
- **4 Sensor Panels** showing real-time data from each location

### 3. View Data in Firebase Cloud
Open: **https://console.firebase.google.com/project/traffic-digital-twin-dad47/database/**

You'll see:
- `sensors` folder with S001, S002, S003, S004
- Each sensor has `readings` with timestamps
- Data updates in real-time as dashboard runs

---

## 🔄 Real-Time Data Flow (Step-by-Step)

### Every 5 Seconds:

1. **Sensors Generate Data**
   ```python
   # iot_sensors/traffic_sensor.py
   S001 collects: {vehicle_count: 45, speed: 35, congestion: "medium"}
   S002 collects: {vehicle_count: 67, speed: 42, congestion: "high"}
   S003 collects: {vehicle_count: 23, speed: 55, congestion: "low"}
   S004 collects: {vehicle_count: 89, speed: 28, congestion: "high"}
   ```

2. **Dashboard Uploads to Firebase**
   ```python
   # dashboard/app.py line 76
   firebase.upload_batch_data(data)
   # → Sends HTTPS request to Google Cloud
   # → Stores at: sensors/S001/readings/2026-01-19T10-15-30/
   ```

3. **Browser Fetches Latest Data**
   ```javascript
   // dashboard/static/js/main.js
   fetch('/api/current-data')  // Every 5 seconds
   // → Updates statistics cards
   // → Refreshes charts
   // → Shows latest sensor readings
   ```

4. **ML Model Makes Predictions**
   ```python
   # ml/lstm_model.py
   model.predict(historical_data)
   # → Returns: Next hour will have 55 vehicles, speed 40 km/h
   ```

---

## 📊 Dashboard Features Explained

### Statistics Cards (Top Row)
- **Total Vehicles**: Sum of all vehicles detected across 4 sensors
- **Avg Speed**: Average speed across all sensors (km/h)
- **Congestion Status**: Overall city congestion (low/medium/high)
- **Active Sensors**: Number of working sensors (should be 4)

### Traffic Flow Chart
- **Line chart** showing vehicle counts over time
- Different colored lines for each sensor (S001-S004)
- Updates every 5 seconds with new data points

### Congestion Distribution
- **Pie chart** showing percentage of sensors at each congestion level
- Green = Low congestion
- Yellow = Medium congestion
- Red = High congestion

### AI Predictions Panel
- Shows **predicted traffic** for the next hour
- Based on LSTM neural network analysis
- Helps city planners anticipate traffic problems

### Sensor Panels
- **4 cards** showing real-time data from each sensor location
- Vehicle count, speed, congestion level
- Weather and temperature
- Green indicator = sensor active

---

## 🧠 How the AI Works

### LSTM Model (Long Short-Term Memory)
```python
# ml/lstm_model.py

1. Training Phase:
   - Collects historical traffic data from Firebase
   - Learns patterns (e.g., rush hour = more vehicles)
   - Adjusts weights over 5 epochs

2. Prediction Phase:
   - Takes recent traffic data as input
   - Processes through neural network layers
   - Outputs: predicted vehicle_count, speed, congestion
```

### Example Prediction:
```
Input: Last 10 readings from Sensor S001
Output: In 1 hour, expect 65 vehicles at 32 km/h (high congestion)
```

---

## 🌐 Cloud Storage Details

### Firebase Realtime Database
- **Region**: Asia-Southeast (Singapore)
- **Type**: NoSQL real-time database
- **Access**: Accessible from anywhere via HTTPS
- **Security**: Protected by service account credentials

### Data Structure:
```json
{
  "sensors": {
    "S001": {
      "readings": {
        "2026-01-19T10-15-30": {
          "vehicle_count": 45,
          "average_speed": 35,
          "congestion_level": "medium",
          "weather_condition": "clear",
          "temperature": 22,
          "timestamp": "2026-01-19T10:15:30"
        }
      }
    }
  }
}
```

---

## 🔧 API Endpoints

The dashboard provides these endpoints:

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Main dashboard page |
| `/api/current-data` | GET | Latest sensor readings |
| `/api/predictions` | GET | AI traffic predictions |
| `/api/statistics` | GET | Overall traffic statistics |
| `/api/historical` | GET | Historical data for charts |
| `/api/sensors` | GET | Individual sensor status |
| `/api/train-model` | POST | Train LSTM model |

---

## 📈 Use Cases

### For City Traffic Management:
1. **Monitor** real-time traffic across 4 key intersections
2. **Predict** rush hour congestion before it happens
3. **Optimize** traffic light timings based on AI predictions
4. **Alert** citizens about high congestion areas

### For Urban Planning:
1. **Analyze** historical traffic patterns
2. **Identify** bottleneck locations
3. **Plan** new roads based on data
4. **Measure** impact of infrastructure changes

### For Smart City Integration:
1. **API-based** architecture for easy integration
2. **Cloud storage** accessible from other city systems
3. **Real-time data** for emergency services
4. **Scalable** to add more sensors

---

## 🎓 Key Technologies Used

| Technology | Purpose | File Location |
|------------|---------|---------------|
| **Python 3.13** | Backend programming | All .py files |
| **Flask** | Web framework | dashboard/app.py |
| **Firebase** | Cloud database | cloud/firebase_real.py |
| **NumPy** | ML calculations | ml/lstm_model.py |
| **Chart.js** | Visualizations | dashboard/static/js/main.js |
| **HTML/CSS/JS** | Frontend UI | dashboard/templates/, static/ |

---

## 🔍 Monitoring & Troubleshooting

### Check Dashboard Status:
```bash
# Dashboard should show:
✅ Successfully connected to Firebase Cloud!
📊 Dashboard will be available at: http://localhost:5000
```

### Test Firebase Connection:
```bash
python test_real_cloud.py
# Should show:
✅ Data uploaded successfully to Firebase Cloud!
```

### View Live Logs:
Open Firebase Console → Database tab → See real-time updates

### Common Issues:
1. **JWT Error**: Run `w32tm /resync` to sync system time
2. **Port 5000 busy**: Stop other Flask apps or use different port
3. **No data in charts**: Refresh browser, check console for errors

---

## 🎯 Next Steps & Enhancements

### Potential Improvements:
1. **Add more sensors** to cover entire city
2. **Implement alerts** for high congestion via SMS/Email
3. **Historical analysis** dashboard with date range filters
4. **Mobile app** for city officials
5. **Integration** with traffic light control systems
6. **Weather API** integration for real weather data
7. **Vehicle type detection** (cars, buses, trucks)
8. **Incident detection** (accidents, roadblocks)

---

## 📞 Quick Reference

**Dashboard URL**: http://localhost:5000  
**Firebase Console**: https://console.firebase.google.com/project/traffic-digital-twin-dad47/database/  
**Refresh Interval**: 5 seconds  
**Number of Sensors**: 4  
**Cloud Region**: Asia-Southeast1 (Singapore)  

---

## ✅ System Status Checklist

- [x] IoT sensors generating data
- [x] Firebase Cloud connected
- [x] Dashboard running on localhost:5000
- [x] Real-time data upload working
- [x] Charts updating every 5 seconds
- [x] ML model making predictions
- [x] All 4 sensors active

---

**Your Traffic Digital Twin is now LIVE! 🎉**

Open http://localhost:5000 in your browser and watch the real-time traffic data flowing from sensors → cloud → dashboard!
