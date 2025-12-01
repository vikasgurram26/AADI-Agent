import random
from datetime import datetime, timedelta

class IoTSensorTool:
    """Simulates fetching real-time data from N-P-K and Soil Moisture sensors."""
    
    def get_soil_data(self, farm_id):
        # Simulating sensor readings
        print(f"[Tool] Connecting to IoT Sensors for Farm {farm_id}...")
        return {
            "nitrogen": random.uniform(20, 100),  # mg/kg
            "phosphorus": random.uniform(10, 60), # mg/kg
            "potassium": random.uniform(100, 300),# mg/kg
            "ph": random.uniform(5.5, 7.5),
            "moisture": random.uniform(20, 80),   # %
            "timestamp": datetime.now().isoformat()
        }

class WeatherAPITool:
    """Simulates fetching 7-day weather forecast."""
    
    def get_forecast(self, location):
        print(f"[Tool] Fetching Weather API for {location}...")
        # Simulating a 3-day forecast
        return {
            "location": location,
            "forecast": [
                {"day": "Today", "condition": "Sunny", "rain_prob": 5},
                {"day": "Tomorrow", "condition": "Cloudy", "rain_prob": 30},
                {"day": "Day 3", "condition": "Heavy Rain", "rain_prob": 85}
            ]
        }