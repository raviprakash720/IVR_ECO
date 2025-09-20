"""Weather API module for Eco - Smart Farming Companion IVR System.

This module handles integration with weather APIs to fetch forecasts for farm locations.
"""

import os
import requests
from dotenv import load_dotenv
from .language_handler import translate_text

# Load environment variables
load_dotenv()

# Get API key from environment variables
WEATHER_API_KEY = os.getenv("WEATHER_API_KEY", "demo_key")

# Default coordinates (can be overridden with stored farm coordinates)
DEFAULT_LAT = 17.3850  # Example: Hyderabad, India
DEFAULT_LON = 78.4867

def get_weather_forecast(language, lat=None, lon=None):
    """Get weather forecast for a specific location.
    
    Args:
        language (str): The language for the response
        lat (float, optional): Latitude of the farm location
        lon (float, optional): Longitude of the farm location
        
    Returns:
        str: Weather forecast information in the specified language
    """
    # Use default coordinates if none provided
    lat = lat or DEFAULT_LAT
    lon = lon or DEFAULT_LON
    
    try:
        # OpenWeatherMap API for demonstration
        url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={WEATHER_API_KEY}&units=metric"
        response = requests.get(url)
        
        if response.status_code == 200:
            data = response.json()
            
            # Extract relevant weather information
            temperature = data["main"]["temp"]
            humidity = data["main"]["humidity"]
            description = data["weather"][0]["description"]
            wind_speed = data["wind"]["speed"]
            
            # Create weather forecast message
            forecast = (
                f"The current weather in your farm area shows a temperature of {temperature} degrees Celsius, "
                f"with {humidity}% humidity. "
                f"Conditions are {description}, with wind speed of {wind_speed} meters per second."
            )
            
            # Translate the forecast to the requested language
            if language != "english":
                forecast = translate_text(forecast, language)
                
            return forecast
        else:
            # Return error message
            error_msg = "Sorry, I couldn't fetch the weather information at this time. Please try again later."
            if language != "english":
                error_msg = translate_text(error_msg, language)
            return error_msg
            
    except Exception as e:
        # Return error message
        error_msg = "Sorry, there was an error fetching the weather information. Please try again later."
        if language != "english":
            error_msg = translate_text(error_msg, language)
        return error_msg

def get_weather_forecast_by_location(language, location_name):
    """Get weather forecast for a named location.
    
    Args:
        language (str): The language for the response
        location_name (str): Name of the location (city, village, etc.)
        
    Returns:
        str: Weather forecast information in the specified language
    """
    try:
        # First, geocode the location name to get coordinates
        geocode_url = f"https://api.openweathermap.org/geo/1.0/direct?q={location_name}&limit=1&appid={WEATHER_API_KEY}"
        geocode_response = requests.get(geocode_url)
        
        if geocode_response.status_code == 200 and geocode_response.json():
            location_data = geocode_response.json()[0]
            lat = location_data["lat"]
            lon = location_data["lon"]
            
            # Now get the weather forecast using the coordinates
            return get_weather_forecast(language, lat, lon)
        else:
            # Return error message
            error_msg = f"Sorry, I couldn't find the location '{location_name}'. Please try a different location."
            if language != "english":
                error_msg = translate_text(error_msg, language)
            return error_msg
            
    except Exception as e:
        # Return error message
        error_msg = "Sorry, there was an error processing your location. Please try again later."
        if language != "english":
            error_msg = translate_text(error_msg, language)
        return error_msg