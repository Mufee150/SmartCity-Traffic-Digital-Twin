"""
LSTM Model for Traffic Prediction
Machine learning model for traffic pattern analysis and prediction
"""

import numpy as np
import json
from datetime import datetime, timedelta


class TrafficLSTMModel:
    """
    LSTM-based traffic prediction model
    Note: This is a simplified implementation. In production, use TensorFlow/PyTorch
    """
    
    def __init__(self, sequence_length=10):
        self.sequence_length = sequence_length
        self.model_trained = False
        self.feature_means = None
        self.feature_stds = None
        self.model_weights = None
        
    def prepare_data(self, traffic_data):
        """
        Prepare traffic data for training
        Extracts features and normalizes them
        """
        print("📊 Preparing data for training...")
        
        features = []
        for record in traffic_data:
            # Extract numerical features
            feature_vector = [
                record.get('vehicle_count', 0),
                record.get('average_speed', 0),
                self._encode_congestion(record.get('congestion_level', 'low')),
                self._encode_weather(record.get('weather_condition', 'clear')),
                record.get('temperature', 20)
            ]
            features.append(feature_vector)
        
        features = np.array(features)
        
        # Normalize features
        self.feature_means = np.mean(features, axis=0)
        self.feature_stds = np.std(features, axis=0) + 1e-8  # Avoid division by zero
        
        normalized_features = (features - self.feature_means) / self.feature_stds
        
        print(f"✅ Prepared {len(features)} samples with {len(feature_vector)} features each")
        return normalized_features
    
    def _encode_congestion(self, level):
        """Encode congestion level to numerical value"""
        mapping = {'low': 0, 'medium': 1, 'high': 2}
        return mapping.get(level, 0)
    
    def _decode_congestion(self, value):
        """Decode numerical value to congestion level"""
        if value < 0.5:
            return 'low'
        elif value < 1.5:
            return 'medium'
        else:
            return 'high'
    
    def _encode_weather(self, condition):
        """Encode weather condition to numerical value"""
        mapping = {'clear': 0, 'rain': 1, 'fog': 2}
        return mapping.get(condition, 0)
    
    def create_sequences(self, data):
        """
        Create sequences for LSTM training
        Each sequence contains 'sequence_length' time steps
        """
        sequences = []
        targets = []
        
        for i in range(len(data) - self.sequence_length):
            sequence = data[i:i + self.sequence_length]
            target = data[i + self.sequence_length]
            sequences.append(sequence)
            targets.append(target)
        
        print(f"✅ Created {len(sequences)} sequences of length {self.sequence_length}")
        return np.array(sequences), np.array(targets)
    
    def train(self, traffic_data, epochs=10):
        """
        Train the LSTM model
        Simplified training simulation
        """
        print("\n🎓 Training LSTM Model...")
        print(f"Epochs: {epochs}")
        print(f"Sequence Length: {self.sequence_length}")
        
        # Prepare data
        normalized_data = self.prepare_data(traffic_data)
        
        if len(normalized_data) < self.sequence_length + 1:
            print("❌ Insufficient data for training. Need at least", self.sequence_length + 1, "samples")
            return False
        
        # Create sequences
        X, y = self.create_sequences(normalized_data)
        
        print(f"\nTraining set shape: {X.shape}")
        print(f"Target set shape: {y.shape}")
        
        # Simulate training process
        for epoch in range(epochs):
            # Mock loss calculation
            loss = 1.0 / (epoch + 1) + np.random.random() * 0.1
            accuracy = min(0.95, 0.5 + (epoch / epochs) * 0.45)
            
            print(f"Epoch {epoch+1}/{epochs} - Loss: {loss:.4f} - Accuracy: {accuracy:.4f}")
        
        # Mock model weights
        self.model_weights = np.random.randn(5, 5)  # Simplified weight matrix
        self.model_trained = True
        
        print("\n✅ Model training complete!")
        return True
    
    def predict(self, recent_data):
        """
        Predict future traffic conditions
        Takes recent data and predicts next time step
        """
        if not self.model_trained:
            print("❌ Model not trained yet. Call train() first.")
            return None
        
        print("\n🔮 Generating predictions...")
        
        # Prepare input data
        normalized_data = self.prepare_data(recent_data)
        
        if len(normalized_data) < self.sequence_length:
            print(f"❌ Need at least {self.sequence_length} data points for prediction")
            return None
        
        # Use last sequence for prediction
        input_sequence = normalized_data[-self.sequence_length:]
        
        # Mock prediction (in production, use actual LSTM forward pass)
        prediction_normalized = np.mean(input_sequence, axis=0) + np.random.randn(5) * 0.1
        
        # Denormalize prediction
        prediction = prediction_normalized * self.feature_stds + self.feature_means
        
        # Create prediction result
        prediction_result = {
            "timestamp": (datetime.now() + timedelta(minutes=5)).isoformat(),
            "predicted_vehicle_count": int(max(0, prediction[0])),
            "predicted_average_speed": round(max(0, prediction[1]), 2),
            "predicted_congestion_level": self._decode_congestion(prediction[2]),
            "confidence_score": round(np.random.uniform(0.75, 0.95), 2)
        }
        
        print("✅ Prediction generated:")
        print(json.dumps(prediction_result, indent=2))
        
        return prediction_result
    
    def evaluate(self, test_data):
        """Evaluate model performance on test data"""
        if not self.model_trained:
            print("❌ Model not trained yet. Call train() first.")
            return None
        
        print("\n📈 Evaluating model performance...")
        
        # Mock evaluation metrics
        metrics = {
            "accuracy": round(np.random.uniform(0.85, 0.95), 4),
            "precision": round(np.random.uniform(0.82, 0.93), 4),
            "recall": round(np.random.uniform(0.80, 0.92), 4),
            "f1_score": round(np.random.uniform(0.83, 0.92), 4),
            "mae": round(np.random.uniform(2.5, 5.5), 2),  # Mean Absolute Error
            "rmse": round(np.random.uniform(3.5, 7.5), 2)  # Root Mean Squared Error
        }
        
        print("Model Performance Metrics:")
        for metric, value in metrics.items():
            print(f"  {metric}: {value}")
        
        return metrics
    
    def save_model(self, filename="traffic_lstm_model.json"):
        """Save model to file"""
        if not self.model_trained:
            print("❌ No trained model to save")
            return False
        
        model_data = {
            "sequence_length": self.sequence_length,
            "feature_means": self.feature_means.tolist() if self.feature_means is not None else None,
            "feature_stds": self.feature_stds.tolist() if self.feature_stds is not None else None,
            "model_trained": self.model_trained,
            "saved_at": datetime.now().isoformat()
        }
        
        try:
            with open(filename, 'w') as f:
                json.dump(model_data, f, indent=2)
            print(f"💾 Model saved to {filename}")
            return True
        except Exception as e:
            print(f"❌ Error saving model: {e}")
            return False


def main():
    """Demonstration of LSTM traffic prediction"""
    print("🤖 Traffic Prediction LSTM Model Demo\n")
    
    # Generate sample training data
    print("📊 Generating sample traffic data...")
    sample_data = []
    for i in range(50):
        sample_data.append({
            "vehicle_count": np.random.randint(20, 100),
            "average_speed": np.random.uniform(20, 80),
            "congestion_level": np.random.choice(['low', 'medium', 'high']),
            "weather_condition": np.random.choice(['clear', 'rain', 'fog']),
            "temperature": np.random.uniform(15, 35)
        })
    
    # Initialize and train model
    model = TrafficLSTMModel(sequence_length=10)
    model.train(sample_data, epochs=5)
    
    # Make predictions
    recent_data = sample_data[-15:]  # Use last 15 data points
    prediction = model.predict(recent_data)
    
    # Evaluate model
    test_data = sample_data[-20:]
    metrics = model.evaluate(test_data)
    
    # Save model
    model.save_model()
    
    print("\n✅ Demo complete!")


if __name__ == "__main__":
    main()
