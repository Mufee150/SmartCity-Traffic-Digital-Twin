// Traffic Digital Twin Dashboard - Frontend Logic

let trafficChart = null;
let congestionChart = null;
let updateInterval = null;

// Initialize dashboard when page loads
document.addEventListener('DOMContentLoaded', function() {
    console.log('🚦 Traffic Digital Twin Dashboard Initialized');
    initializeCharts();
    loadInitialData();
    startAutoRefresh();
});

// Initialize Chart.js charts
function initializeCharts() {
    // Traffic Flow Chart
    const trafficCtx = document.getElementById('trafficChart').getContext('2d');
    trafficChart = new Chart(trafficCtx, {
        type: 'line',
        data: {
            labels: [],
            datasets: [{
                label: 'Vehicle Count',
                data: [],
                borderColor: '#3b82f6',
                backgroundColor: 'rgba(59, 130, 246, 0.1)',
                tension: 0.4,
                fill: true
            }, {
                label: 'Average Speed',
                data: [],
                borderColor: '#10b981',
                backgroundColor: 'rgba(16, 185, 129, 0.1)',
                tension: 0.4,
                fill: true
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    labels: { color: '#f1f5f9' }
                }
            },
            scales: {
                y: {
                    ticks: { color: '#94a3b8' },
                    grid: { color: '#334155' }
                },
                x: {
                    ticks: { color: '#94a3b8' },
                    grid: { color: '#334155' }
                }
            }
        }
    });

    // Congestion Distribution Chart
    const congestionCtx = document.getElementById('congestionChart').getContext('2d');
    congestionChart = new Chart(congestionCtx, {
        type: 'doughnut',
        data: {
            labels: ['Low', 'Medium', 'High'],
            datasets: [{
                data: [0, 0, 0],
                backgroundColor: [
                    'rgba(16, 185, 129, 0.8)',
                    'rgba(245, 158, 11, 0.8)',
                    'rgba(239, 68, 68, 0.8)'
                ],
                borderColor: [
                    '#10b981',
                    '#f59e0b',
                    '#ef4444'
                ],
                borderWidth: 2
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    labels: { color: '#f1f5f9' }
                }
            }
        }
    });
}

// Load initial data
async function loadInitialData() {
    updateStatus('Connected', true);
    await refreshData();
}

// Refresh all data
async function refreshData() {
    try {
        await Promise.all([
            updateCurrentData(),
            updateStatistics(),
            updatePredictions(),
            updateHistoricalData()
        ]);
        updateLastUpdateTime();
    } catch (error) {
        console.error('Error refreshing data:', error);
        updateStatus('Error', false);
    }
}

// Update current sensor data
async function updateCurrentData() {
    try {
        const response = await fetch('/api/current-data');
        const data = await response.json();
        
        console.log('📊 Received sensor data:', data);
        console.log('📊 Data type:', Array.isArray(data) ? 'Array' : typeof data);
        
        const container = document.getElementById('sensorsContainer');
        container.innerHTML = '';
        
        if (!Array.isArray(data)) {
            console.error('❌ Data is not an array!', data);
            container.innerHTML = '<p class="loading">Error: Expected array data</p>';
            return;
        }
        
        if (data.length === 0) {
            container.innerHTML = '<p class="loading">No sensor data available</p>';
            return;
        }
        
        data.forEach(sensor => {
            const sensorCard = createSensorCard(sensor);
            container.appendChild(sensorCard);
        });
        
        console.log(`✅ Rendered ${data.length} sensor cards`);
    } catch (error) {
        console.error('❌ Error updating sensor data:', error);
        const container = document.getElementById('sensorsContainer');
        container.innerHTML = `<p class="loading">Error loading sensors: ${error.message}</p>`;
    }
}

// Create sensor card element
function createSensorCard(sensor) {
    const card = document.createElement('div');
    card.className = 'sensor-card';
    
    const congestionClass = `congestion-${sensor.congestion_level}`;
    
    card.innerHTML = `
        <div class="sensor-header">
            <div>
                <div class="sensor-id">${sensor.sensor_id}</div>
                <div class="sensor-location">📍 ${sensor.location}</div>
            </div>
            <span class="congestion-badge ${congestionClass}">${sensor.congestion_level.toUpperCase()}</span>
        </div>
        <div class="sensor-data">
            <div class="data-item">
                <span class="data-label">Vehicles:</span>
                <span class="data-value">${sensor.vehicle_count}</span>
            </div>
            <div class="data-item">
                <span class="data-label">Speed:</span>
                <span class="data-value">${sensor.average_speed} km/h</span>
            </div>
            <div class="data-item">
                <span class="data-label">Weather:</span>
                <span class="data-value">${getWeatherIcon(sensor.weather_condition)} ${sensor.weather_condition}</span>
            </div>
            <div class="data-item">
                <span class="data-label">Temperature:</span>
                <span class="data-value">${sensor.temperature}°C</span>
            </div>
        </div>
    `;
    
    return card;
}

// Get weather icon
function getWeatherIcon(weather) {
    const icons = {
        'clear': '☀️',
        'rain': '🌧️',
        'fog': '🌫️',
        'snow': '❄️',
        'cloud': '☁️'
    };
    return icons[weather] || '🌤️';
}

// Update statistics
async function updateStatistics() {
    try {
        const response = await fetch('/api/statistics');
        const stats = await response.json();
        
        document.getElementById('totalVehicles').textContent = stats.total_vehicles || 0;
        document.getElementById('avgSpeed').textContent = stats.average_speed || 0;
        document.getElementById('activeSensors').textContent = stats.active_sensors || 0;
        document.getElementById('totalReadings').textContent = stats.total_readings || 0;
        
        // Update congestion chart
        if (stats.congestion_distribution) {
            congestionChart.data.datasets[0].data = [
                stats.congestion_distribution.low || 0,
                stats.congestion_distribution.medium || 0,
                stats.congestion_distribution.high || 0
            ];
            congestionChart.update();
        }
    } catch (error) {
        console.error('Error updating statistics:', error);
    }
}

// Update predictions
async function updatePredictions() {
    try {
        const response = await fetch('/api/predictions');
        const prediction = await response.json();
        
        const container = document.getElementById('predictionsContainer');
        
        if (prediction.message) {
            container.innerHTML = `<p class="loading">${prediction.message}</p>`;
        } else {
            container.innerHTML = `
                <div class="prediction-card">
                    <div class="prediction-item">
                        <span class="prediction-label">🔮 Predicted Time:</span>
                        <span class="prediction-value">${new Date(prediction.timestamp).toLocaleTimeString()}</span>
                    </div>
                    <div class="prediction-item">
                        <span class="prediction-label">🚗 Vehicle Count:</span>
                        <span class="prediction-value">${prediction.predicted_vehicle_count}</span>
                    </div>
                    <div class="prediction-item">
                        <span class="prediction-label">🏎️ Average Speed:</span>
                        <span class="prediction-value">${prediction.predicted_average_speed} km/h</span>
                    </div>
                    <div class="prediction-item">
                        <span class="prediction-label">🚦 Congestion Level:</span>
                        <span class="prediction-value congestion-badge congestion-${prediction.predicted_congestion_level}">
                            ${prediction.predicted_congestion_level.toUpperCase()}
                        </span>
                    </div>
                    <div class="confidence-score">
                        <div class="prediction-label">Confidence Score</div>
                        <div class="prediction-value">${(prediction.confidence_score * 100).toFixed(0)}%</div>
                        <div class="confidence-bar">
                            <div class="confidence-fill" style="width: ${prediction.confidence_score * 100}%"></div>
                        </div>
                    </div>
                </div>
            `;
        }
    } catch (error) {
        console.error('Error updating predictions:', error);
    }
}

// Update historical data chart
async function updateHistoricalData() {
    try {
        const response = await fetch('/api/historical');
        const data = await response.json();
        
        if (data.length > 0) {
            // Aggregate data by timestamp
            const aggregated = {};
            data.forEach(d => {
                const time = new Date(d.timestamp).toLocaleTimeString();
                if (!aggregated[time]) {
                    aggregated[time] = { vehicles: [], speeds: [] };
                }
                aggregated[time].vehicles.push(d.vehicle_count);
                aggregated[time].speeds.push(d.average_speed);
            });
            
            const labels = Object.keys(aggregated).slice(-15);
            const vehicleData = labels.map(time => {
                const avg = aggregated[time].vehicles.reduce((a, b) => a + b, 0) / aggregated[time].vehicles.length;
                return Math.round(avg);
            });
            const speedData = labels.map(time => {
                const avg = aggregated[time].speeds.reduce((a, b) => a + b, 0) / aggregated[time].speeds.length;
                return Math.round(avg);
            });
            
            trafficChart.data.labels = labels;
            trafficChart.data.datasets[0].data = vehicleData;
            trafficChart.data.datasets[1].data = speedData;
            trafficChart.update();
        }
    } catch (error) {
        console.error('Error updating historical data:', error);
    }
}

// Train ML model
async function trainModel() {
    try {
        const btn = event.target;
        btn.disabled = true;
        btn.textContent = '🎓 Training...';
        
        const response = await fetch('/api/train-model');
        const result = await response.json();
        
        if (result.status === 'success') {
            alert('✅ Model trained successfully!');
            await updatePredictions();
        } else {
            alert('❌ ' + result.message);
        }
        
        btn.disabled = false;
        btn.textContent = '🎓 Train Model';
    } catch (error) {
        console.error('Error training model:', error);
        alert('❌ Error training model');
    }
}

// Update status badge
function updateStatus(text, isOnline) {
    const statusText = document.getElementById('statusText');
    const statusDot = document.querySelector('.status-dot');
    
    statusText.textContent = text;
    statusDot.style.background = isOnline ? '#22c55e' : '#ef4444';
}

// Update last update time
function updateLastUpdateTime() {
    document.getElementById('lastUpdate').textContent = new Date().toLocaleTimeString();
}

// Start auto-refresh
function startAutoRefresh() {
    // Refresh every 5 seconds
    updateInterval = setInterval(refreshData, 5000);
}

// Stop auto-refresh (called when page unloads)
window.addEventListener('beforeunload', () => {
    if (updateInterval) {
        clearInterval(updateInterval);
    }
});
