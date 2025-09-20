# Eco - Smart Farming Companion IVR System

A multi-language Interactive Voice Response (IVR) system designed to provide farmers with essential information and services through a simple phone call.

## Features

- **Multi-language Support**: Telugu, English, and Hindi
- **Weather Information**: Get real-time weather forecasts for farm locations
- **Market Prices**: Access latest mandi prices for various crops and regions
- **Government Schemes**: Information about agricultural schemes and subsidies
- **AI Farming Assistant**: Voice-based AI chatbot for farming queries
- **Expert Connection**: Option to connect with human farming experts

## System Flow

1. **Greeting**: Welcome message plays when a call is received
2. **Language Selection**: Caller selects preferred language (Telugu, English, Hindi)
3. **Main Menu**: Options for different services based on caller input
   - Press 1: Weather forecast
   - Press 2: Market prices
   - Press 3: Government schemes
   - Press 4: AI Farming Assistant
   - Press 5: Connect to human expert
4. **Service Delivery**: System provides requested information or connection
5. **Call Ending**: Polite goodbye message before ending the call

## Technical Requirements

- Python 3.8+
- Twilio account for telephony services
- FastAPI for web server
- API keys for weather and market data services
- Gemini or OpenAI API key for AI assistant

## Setup Instructions

### 1. Clone the Repository

```bash
git clone <repository-url>
cd IVR_ECO
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Environment Configuration

Create a `.env` file in the project root with the following variables:

```
# Twilio Configuration
TWILIO_ACCOUNT_SID=your_twilio_account_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_PHONE_NUMBER=your_twilio_phone_number

# Expert Contact
EXPERT_PHONE_NUMBER=farming_expert_phone_number

# API Keys
WEATHER_API_KEY=your_openweathermap_api_key
MARKET_API_KEY=your_market_api_key

# AI Integration
GEMINI_API_KEY=your_gemini_api_key
OPENAI_API_KEY=your_openai_api_key
```

### 4. Start the Server

```bash
python main.py
```

The server will start on `http://localhost:8000`

### 5. Configure Twilio Webhook

In your Twilio phone number settings, set the voice webhook URL to:

```
http://your-server-address/ivr/welcome
```

You can use ngrok to expose your local server to the internet during development:

```bash
ngrok http 8000
```

## Customization

### Adding New Languages

To add support for additional languages, update the following files:

1. `modules/language_handler.py`: Add language prompts and TTS configuration
2. `modules/govt_schemes.py`: Add translated government scheme information

### Modifying Menu Options

To change the main menu options or add new services, update:

1. `main.py`: Modify the menu_selection function
2. `modules/language_handler.py`: Update the main_menu prompts

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Twilio for telephony services
- OpenWeatherMap for weather data
- Google for Gemini AI capabilities