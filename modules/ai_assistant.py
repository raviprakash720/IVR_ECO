"""AI Farming Assistant module for Eco - Smart Farming Companion IVR System.

This module handles integration with AI models for providing farming assistance.
"""

import os
import json
import google.generativeai as genai
from twilio.twiml.voice_response import VoiceResponse, Gather
from dotenv import load_dotenv
from .language_handler import get_language_prompt, translate_text, text_to_speech

# Load environment variables
load_dotenv()

# Get API keys from environment variables
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "demo_key")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "demo_key")

# Configure Gemini API
genai.configure(api_key=GEMINI_API_KEY)

def connect_to_ai_assistant(response, language):
    """Connect the caller to the AI Farming Assistant.
    
    Args:
        response (VoiceResponse): The Twilio VoiceResponse object
        language (str): The language for the response
        
    Returns:
        VoiceResponse: The updated Twilio VoiceResponse object
    """
    # Get the AI assistant intro prompt in the selected language
    ai_intro = get_language_prompt(language, "ai_assistant_intro")
    
    # Add the intro message
    response.say(ai_intro)
    
    # Set up recording for the user's question
    response.record(
        action="/ivr/ai_response",
        method="POST",
        max_length=30,  # Maximum recording length in seconds
        timeout=5,      # Stop recording after 5 seconds of silence
        transcribe=True, # Enable transcription
        transcribeCallback="/ivr/ai_transcribe"
    )
    
    return response

def process_ai_query(query, language):
    """Process a query using the AI model and return a response.
    
    Args:
        query (str): The user's query
        language (str): The language for the response
        
    Returns:
        str: The AI's response in the specified language
    """
    try:
        # Define the system prompt for farming-specific assistance
        system_prompt = """
        You are an AI Farming Assistant for 'Eco - Smart Farming Companion'. 
        Provide helpful, accurate, and concise information to farmers about:
        - Crop management and best practices
        - Pest and disease identification and treatment
        - Soil health and fertilization
        - Water management and irrigation
        - Weather adaptation strategies
        - Sustainable and organic farming methods
        - Farm equipment and technology
        
        Keep responses brief (under 30 seconds when spoken) and practical.
        Focus on actionable advice that farmers can implement.
        """
        
        # Use Gemini API for generating responses
        model = genai.GenerativeModel('gemini-pro')
        response = model.generate_content(
            [
                {"role": "system", "parts": [system_prompt]},
                {"role": "user", "parts": [query]}
            ]
        )
        
        ai_response = response.text
        
        # Translate the response if needed
        if language != "english":
            ai_response = translate_text(ai_response, language)
            
        return ai_response
        
    except Exception as e:
        # Return error message
        error_msg = "Sorry, I couldn't process your question. Please try again later."
        if language != "english":
            error_msg = translate_text(error_msg, language)
        return error_msg

def handle_ai_response(transcription, language):
    """Handle the AI response to the user's transcribed query.
    
    Args:
        transcription (str): The transcribed user query
        language (str): The language for the response
        
    Returns:
        VoiceResponse: The Twilio VoiceResponse object with the AI's response
    """
    # Create a new TwiML response
    response = VoiceResponse()
    
    # Process the query and get the AI response
    ai_response = process_ai_query(transcription, language)
    
    # Convert the AI response to speech
    response.say(ai_response)
    
    # Ask if the user wants to ask another question
    gather = Gather(num_digits=1, action="/ivr/ai_followup", method="POST")
    
    if language == "english":
        gather.say("Press 1 to ask another question, or press 2 to return to the main menu.")
    elif language == "telugu":
        gather.say("మరొక ప్రశ్న అడగడానికి 1 నొక్కండి, లేదా ప్రధాన మెనుకి తిరిగి వెళ్లడానికి 2 నొక్కండి.")
    elif language == "hindi":
        gather.say("एक और सवाल पूछने के लिए 1 दबाएं, या मुख्य मेनू पर वापस जाने के लिए 2 दबाएं।")
    
    response.append(gather)
    
    # If no input is received, end the call
    goodbye_prompt = get_language_prompt(language, "goodbye")
    response.say(goodbye_prompt)
    response.hangup()
    
    return response