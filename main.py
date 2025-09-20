import os
import json
from fastapi import FastAPI, Request, Response
from fastapi.responses import JSONResponse
from twilio.twiml.voice_response import VoiceResponse, Gather
from dotenv import load_dotenv

# Import our modules
from modules.language_handler import get_language_prompt, translate_text
from modules.weather_api import get_weather_forecast
from modules.market_prices import get_market_prices
from modules.govt_schemes import get_govt_schemes_info
from modules.ai_assistant import connect_to_ai_assistant
from modules.call_handler import forward_to_expert, end_call

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(title="Eco - Smart Farming Companion IVR")

# Store session data (in a real app, use a database)
session_data = {}

@app.get("/")
def read_root():
    return {"message": "Eco - Smart Farming Companion IVR System is running"}

@app.post("/ivr/welcome")
async def welcome_ivr(request: Request):
    """Entry point for the IVR system"""
    # Create a new TwiML response
    response = VoiceResponse()
    
    # Add the welcome message
    response.say("Welcome to Eco – Smart Farming Companion.")
    
    # Create a gather for language selection
    gather = Gather(num_digits=1, action="/ivr/language", method="POST")
    gather.say("Press 1 for Telugu, Press 2 for English, Press 3 for Hindi.")
    response.append(gather)
    
    # If no input is received, retry
    response.redirect("/ivr/welcome")
    
    return Response(content=str(response), media_type="application/xml")

@app.post("/ivr/language")
async def language_selection(request: Request):
    """Handle language selection"""
    # Get form data from the request
    form_data = await request.form()
    digits_pressed = form_data.get("Digits", None)
    caller_id = form_data.get("CallSid", "unknown")
    
    # Map digit to language
    language_map = {"1": "telugu", "2": "english", "3": "hindi"}
    selected_language = language_map.get(digits_pressed, "english")
    
    # Store the selected language in session data
    session_data[caller_id] = {"language": selected_language}
    
    # Create a new TwiML response
    response = VoiceResponse()
    
    # Get the main menu prompt in the selected language
    main_menu_prompt = get_language_prompt(selected_language, "main_menu")
    
    # Create a gather for main menu selection
    gather = Gather(num_digits=1, action="/ivr/menu", method="POST")
    gather.say(main_menu_prompt)
    response.append(gather)
    
    # If no input is received, retry
    response.redirect("/ivr/language")
    
    return Response(content=str(response), media_type="application/xml")

@app.post("/ivr/menu")
async def menu_selection(request: Request):
    """Handle main menu selection"""
    # Get form data from the request
    form_data = await request.form()
    digits_pressed = form_data.get("Digits", None)
    caller_id = form_data.get("CallSid", "unknown")
    
    # Get the caller's language preference
    caller_data = session_data.get(caller_id, {"language": "english"})
    language = caller_data.get("language")
    
    # Create a new TwiML response
    response = VoiceResponse()
    
    # Process the selected option
    if digits_pressed == "1":
        # Weather information
        weather_info = get_weather_forecast(language)
        response.say(weather_info)
        response = end_call(response, language)
    
    elif digits_pressed == "2":
        # Market prices
        market_info = get_market_prices(language)
        response.say(market_info)
        response = end_call(response, language)
    
    elif digits_pressed == "3":
        # Government schemes
        govt_info = get_govt_schemes_info(language)
        response.say(govt_info)
        response = end_call(response, language)
    
    elif digits_pressed == "4":
        # AI Farming Assistant
        response = connect_to_ai_assistant(response, language)
    
    elif digits_pressed == "5":
        # Forward to human expert
        response = forward_to_expert(response, language)
    
    else:
        # Invalid option
        invalid_prompt = get_language_prompt(language, "invalid_option")
        response.say(invalid_prompt)
        
        # Return to main menu
        gather = Gather(num_digits=1, action="/ivr/menu", method="POST")
        main_menu_prompt = get_language_prompt(language, "main_menu")
        gather.say(main_menu_prompt)
        response.append(gather)
    
    return Response(content=str(response), media_type="application/xml")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)