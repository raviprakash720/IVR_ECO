"""Market Prices API module for Eco - Smart Farming Companion IVR System.

This module handles integration with market price APIs to fetch latest mandi prices.
"""

import os
import requests
from dotenv import load_dotenv
from .language_handler import translate_text

# Load environment variables
load_dotenv()

# Get API key from environment variables
MARKET_API_KEY = os.getenv("MARKET_API_KEY", "demo_key")

# Sample market data (for demonstration purposes)
sample_market_data = {
    "rice": {
        "telangana": 2200,  # Price per quintal in INR
        "andhra_pradesh": 2150,
        "maharashtra": 2250,
    },
    "wheat": {
        "punjab": 2100,
        "haryana": 2050,
        "uttar_pradesh": 1950,
    },
    "cotton": {
        "gujarat": 6500,
        "maharashtra": 6300,
        "telangana": 6400,
    },
    "sugarcane": {
        "uttar_pradesh": 350,  # Price per quintal in INR
        "maharashtra": 330,
        "karnataka": 340,
    },
}

def get_market_prices(language, crop=None, region=None):
    """Get market prices for a specific crop and region.
    
    Args:
        language (str): The language for the response
        crop (str, optional): The crop name
        region (str, optional): The region/state name
        
    Returns:
        str: Market price information in the specified language
    """
    try:
        # In a real implementation, this would call an actual market price API
        # For demonstration, we'll use the sample data
        
        # If no crop specified, provide prices for common crops
        if not crop:
            # Create a summary of prices for common crops
            price_info = "Here are the latest market prices for common crops. "
            
            for crop_name, regions in sample_market_data.items():
                # Get the average price across regions
                avg_price = sum(regions.values()) / len(regions)
                price_info += f"The average price for {crop_name} is {avg_price:.2f} rupees per quintal. "
        
        # If crop is specified but no region
        elif crop.lower() in sample_market_data and not region:
            regions = sample_market_data[crop.lower()]
            price_info = f"Here are the latest market prices for {crop}. "
            
            for region_name, price in regions.items():
                # Format region name for display (replace underscores with spaces and capitalize)
                display_region = region_name.replace('_', ' ').title()
                price_info += f"In {display_region}, the price is {price} rupees per quintal. "
        
        # If both crop and region are specified
        elif crop.lower() in sample_market_data and region:
            # Normalize region name for lookup
            normalized_region = region.lower().replace(' ', '_')
            
            if normalized_region in sample_market_data[crop.lower()]:
                price = sample_market_data[crop.lower()][normalized_region]
                display_region = normalized_region.replace('_', ' ').title()
                price_info = f"The current market price for {crop} in {display_region} is {price} rupees per quintal."
            else:
                price_info = f"Sorry, I don't have price information for {crop} in {region}. Please try another region."
        
        else:
            price_info = f"Sorry, I don't have price information for {crop}. Please try another crop like rice, wheat, cotton, or sugarcane."
        
        # Translate the price information to the requested language
        if language != "english":
            price_info = translate_text(price_info, language)
            
        return price_info
            
    except Exception as e:
        # Return error message
        error_msg = "Sorry, there was an error fetching the market price information. Please try again later."
        if language != "english":
            error_msg = translate_text(error_msg, language)
        return error_msg

def get_market_trends(language, crop=None, days=7):
    """Get market price trends for a specific crop over a period.
    
    Args:
        language (str): The language for the response
        crop (str, optional): The crop name
        days (int, optional): Number of days for trend analysis
        
    Returns:
        str: Market trend information in the specified language
    """
    try:
        # In a real implementation, this would call an actual market price API with historical data
        # For demonstration, we'll return a static message
        
        if crop and crop.lower() in sample_market_data:
            trend_info = f"Over the past {days} days, the price of {crop} has increased by approximately 3%. "
            trend_info += "Market analysts predict stable prices for the next week with a possible slight increase due to seasonal demand."
        else:
            trend_info = "Overall agricultural commodity prices have remained stable over the past week with minor fluctuations of 1-2%."
        
        # Translate the trend information to the requested language
        if language != "english":
            trend_info = translate_text(trend_info, language)
            
        return trend_info
            
    except Exception as e:
        # Return error message
        error_msg = "Sorry, there was an error fetching the market trend information. Please try again later."
        if language != "english":
            error_msg = translate_text(error_msg, language)
        return error_msg