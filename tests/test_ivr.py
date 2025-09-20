"""Tests for the Eco - Smart Farming Companion IVR System."""

import os
import sys
import unittest
from unittest.mock import patch, MagicMock
from fastapi.testclient import TestClient

# Add parent directory to path to import modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import app
from modules.language_handler import get_language_prompt, translate_text
from modules.weather_api import get_weather_forecast
from modules.market_prices import get_market_prices
from modules.govt_schemes import get_govt_schemes_info

# Create test client
client = TestClient(app)

class TestIVRSystem(unittest.TestCase):
    """Test cases for the IVR system."""
    
    def test_root_endpoint(self):
        """Test the root endpoint."""
        response = client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"message": "Eco - Smart Farming Companion IVR System is running"})
    
    @patch('modules.language_handler.translate_text')
    def test_language_handler(self, mock_translate):
        """Test the language handler module."""
        # Test English prompt
        english_prompt = get_language_prompt("english", "main_menu")
        self.assertIn("Press 1 for Weather forecast", english_prompt)
        
        # Test Telugu prompt
        telugu_prompt = get_language_prompt("telugu", "main_menu")
        self.assertIn("వాతావరణ సమాచారం కోసం 1 నొక్కండి", telugu_prompt)
        
        # Test Hindi prompt
        hindi_prompt = get_language_prompt("hindi", "main_menu")
        self.assertIn("मौसम की जानकारी के लिए 1 दबाएं", hindi_prompt)
        
        # Test translation function
        mock_translate.return_value = "Translated text"
        result = translate_text("Original text", "telugu")
        self.assertEqual(result, "Translated text")
        mock_translate.assert_called_once_with("Original text", "telugu")
    
    @patch('modules.weather_api.requests.get')
    def test_weather_api(self, mock_get):
        """Test the weather API module."""
        # Mock the API response
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "main": {"temp": 25, "humidity": 65},
            "weather": [{"description": "clear sky"}],
            "wind": {"speed": 3.5}
        }
        mock_get.return_value = mock_response
        
        # Test the weather forecast function
        result = get_weather_forecast("english")
        self.assertIn("temperature of 25 degrees Celsius", result)
        self.assertIn("65% humidity", result)
        self.assertIn("clear sky", result)
    
    def test_market_prices(self):
        """Test the market prices module."""
        # Test getting market prices for a specific crop and region
        result = get_market_prices("english", "rice", "telangana")
        self.assertIn("rice", result.lower())
        self.assertIn("telangana", result.lower())
        
        # Test getting market prices for a crop without specifying region
        result = get_market_prices("english", "wheat")
        self.assertIn("wheat", result.lower())
        
        # Test getting market prices without specifying crop or region
        result = get_market_prices("english")
        self.assertIn("latest market prices", result.lower())
    
    def test_govt_schemes(self):
        """Test the government schemes module."""
        # Test getting information about all schemes
        result = get_govt_schemes_info("english")
        self.assertIn("PM-KISAN", result)
        self.assertIn("PMFBY", result)
        self.assertIn("Soil Health Card", result)
        
        # Test getting information about a specific scheme
        result = get_govt_schemes_info("english", "pm_kisan")
        self.assertIn("Pradhan Mantri Kisan Samman Nidhi", result)
        self.assertIn("6,000 rupees per year", result)

if __name__ == "__main__":
    unittest.main()