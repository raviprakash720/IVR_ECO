"""Language handler module for Eco - Smart Farming Companion IVR System.

This module handles language selection, translation, and text-to-speech functionality.
"""

from gtts import gTTS
import os
import tempfile

# Language prompts dictionary
language_prompts = {
    "english": {
        "main_menu": "Press 1 for Weather forecast. Press 2 for Market prices. "
                     "Press 3 for Government schemes and subsidies. "
                     "Press 4 to connect to AI Farming Assistant. "
                     "Press 5 to speak with a human expert.",
        "invalid_option": "Sorry, that's not a valid option.",
        "goodbye": "Thank you for using Eco – Smart Farming Companion. Goodbye.",
        "connecting_expert": "Connecting you to a farming expert. Please hold.",
        "ai_assistant_intro": "Connecting you to our AI Farming Assistant. Please speak after the beep."
    },
    "telugu": {
        "main_menu": "వాతావరణ సమాచారం కోసం 1 నొక్కండి. మార్కెట్ ధరల కోసం 2 నొక్కండి. "
                     "ప్రభుత్వ పథకాల కోసం 3 నొక్కండి. "
                     "AI వ్యవసాయ సహాయకుడితో మాట్లాడటానికి 4 నొక్కండి. "
                     "నిపుణుడితో మాట్లాడటానికి 5 నొక్కండి.",
        "invalid_option": "క్షమించండి, అది చెల్లని ఎంపిక.",
        "goodbye": "ఎకో - స్మార్ట్ ఫార్మింగ్ కంపానియన్‌ని ఉపయోగించినందుకు ధన్యవాదాలు. వీడ్కోలు.",
        "connecting_expert": "మిమ్మల్ని వ్యవసాయ నిపుణుడికి కనెక్ట్ చేస్తున్నాము. దయచేసి వేచి ఉండండి.",
        "ai_assistant_intro": "మిమ్మల్ని మా AI వ్యవసాయ సహాయకుడికి కనెక్ట్ చేస్తున్నాము. బీప్ తర్వాత మాట్లాడండి."
    },
    "hindi": {
        "main_menu": "मौसम की जानकारी के लिए 1 दबाएं। बाजार मूल्य के लिए 2 दबाएं। "
                     "सरकारी योजनाओं के लिए 3 दबाएं। "
                     "AI कृषि सहायक से जुड़ने के लिए 4 दबाएं। "
                     "विशेषज्ञ से बात करने के लिए 5 दबाएं।",
        "invalid_option": "क्षमा करें, यह एक मान्य विकल्प नहीं है।",
        "goodbye": "इको - स्मार्ट फार्मिंग कंपैनियन का उपयोग करने के लिए धन्यवाद। अलविदा।",
        "connecting_expert": "आपको कृषि विशेषज्ञ से जोड़ा जा रहा है। कृपया प्रतीक्षा करें।",
        "ai_assistant_intro": "आपको हमारे AI कृषि सहायक से जोड़ा जा रहा है। कृपया बीप के बाद बोलें।"
    }
}

def get_language_prompt(language, prompt_key):
    """Get a prompt in the specified language.
    
    Args:
        language (str): The language code (english, telugu, hindi)
        prompt_key (str): The key for the prompt
        
    Returns:
        str: The prompt in the specified language
    """
    # Default to English if language not found
    if language not in language_prompts:
        language = "english"
    
    # Default to empty string if prompt key not found
    return language_prompts[language].get(prompt_key, "")

def translate_text(text, target_language):
    """Translate text to the target language.
    
    In a production environment, this would use a translation API.
    For this example, we'll return predefined translations.
    
    Args:
        text (str): The text to translate
        target_language (str): The target language code
        
    Returns:
        str: The translated text
    """
    # In a real implementation, this would call a translation API
    # For now, we'll just return the original text if it's English
    # or a placeholder for other languages
    if target_language == "english":
        return text
    
    # For demo purposes, we'll just return a message about translation
    return f"This would be translated to {target_language}: {text}"

def text_to_speech(text, language):
    """Convert text to speech in the specified language.
    
    Args:
        text (str): The text to convert to speech
        language (str): The language code
        
    Returns:
        str: Path to the audio file
    """
    # Map our language codes to gTTS language codes
    language_map = {
        "english": "en",
        "telugu": "te",
        "hindi": "hi"
    }
    
    # Default to English if language not found
    gtts_lang = language_map.get(language, "en")
    
    # Create a temporary file for the audio
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as temp_file:
        # Generate the speech audio
        tts = gTTS(text=text, lang=gtts_lang, slow=False)
        tts.save(temp_file.name)
        
        return temp_file.name