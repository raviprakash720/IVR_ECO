"""Call Handler module for Eco - Smart Farming Companion IVR System.

This module handles call forwarding to human experts and call ending functionality.
"""

import os
from twilio.twiml.voice_response import VoiceResponse, Dial
from dotenv import load_dotenv
from .language_handler import get_language_prompt

# Load environment variables
load_dotenv()

# Get expert contact numbers from environment variables
EXPERT_PHONE_NUMBER = os.getenv("EXPERT_PHONE_NUMBER", "+1234567890")  # Default placeholder

def forward_to_expert(response, language):
    """Forward the call to a human farming expert.
    
    Args:
        response (VoiceResponse): The Twilio VoiceResponse object
        language (str): The language for the response
        
    Returns:
        VoiceResponse: The updated Twilio VoiceResponse object
    """
    # Get the connecting to expert prompt in the selected language
    connecting_prompt = get_language_prompt(language, "connecting_expert")
    
    # Add the connecting message
    response.say(connecting_prompt)
    
    # Create a Dial verb to forward the call
    dial = Dial()
    dial.number(EXPERT_PHONE_NUMBER)
    
    # Add the Dial verb to the response
    response.append(dial)
    
    # If the call with the expert ends, say goodbye and hang up
    goodbye_prompt = get_language_prompt(language, "goodbye")
    response.say(goodbye_prompt)
    response.hangup()
    
    return response

def end_call(response, language):
    """End the call with a polite goodbye message.
    
    Args:
        response (VoiceResponse): The Twilio VoiceResponse object
        language (str): The language for the response
        
    Returns:
        VoiceResponse: The updated Twilio VoiceResponse object
    """
    # Get the goodbye prompt in the selected language
    goodbye_prompt = get_language_prompt(language, "goodbye")
    
    # Add the goodbye message
    response.say(goodbye_prompt)
    
    # Hang up the call
    response.hangup()
    
    return response

def handle_invalid_input(response, language, redirect_url):
    """Handle invalid user input.
    
    Args:
        response (VoiceResponse): The Twilio VoiceResponse object
        language (str): The language for the response
        redirect_url (str): The URL to redirect to after the message
        
    Returns:
        VoiceResponse: The updated Twilio VoiceResponse object
    """
    # Get the invalid option prompt in the selected language
    invalid_prompt = get_language_prompt(language, "invalid_option")
    
    # Add the invalid option message
    response.say(invalid_prompt)
    
    # Redirect to the specified URL
    response.redirect(redirect_url)
    
    return response

def handle_timeout(response, language):
    """Handle call timeout when no input is received.
    
    Args:
        response (VoiceResponse): The Twilio VoiceResponse object
        language (str): The language for the response
        
    Returns:
        VoiceResponse: The updated Twilio VoiceResponse object
    """
    # Create a timeout message
    if language == "english":
        timeout_msg = "We haven't received any input. If you need assistance, please call back later."
    elif language == "telugu":
        timeout_msg = "మేము ఎటువంటి ఇన్‌పుట్‌ను స్వీకరించలేదు. మీకు సహాయం అవసరమైతే, దయచేసి తర్వాత మళ్లీ కాల్ చేయండి."
    elif language == "hindi":
        timeout_msg = "हमें कोई इनपुट प्राप्त नहीं हुआ है। यदि आपको सहायता की आवश्यकता है, तो कृपया बाद में कॉल करें।"
    else:
        timeout_msg = "We haven't received any input. If you need assistance, please call back later."
    
    # Add the timeout message
    response.say(timeout_msg)
    
    # End the call
    return end_call(response, language)