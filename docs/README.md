# MyOnly: Desktop Companion (Fu Weijun Edition)

A Python-based desktop pet with AI chat capabilities, utilizing PyQt6 and LLM APIs.

## Features

🎨 **Modern UI**
- Semi-transparent chat window with iMessage-style bubbles
- Frameless, always-on-top design
- Smooth animations and magnetic docking

🤖 **AI Integration**
- Support for OpenAI Compatible APIs and Google Gemini
- Customizable system prompts and persona
- Full conversation history and context awareness

🖱️ **Interactive Experience**
- Click and drag to move around your desktop
- Left-click to toggle chat window
- Right-click for settings and configuration

🌍 **Cross-Platform Support**
- Works on Windows, macOS, and Linux
- Uses Python requests library for reliable HTTP communication
- Full Unicode support for international languages and emojis

## Installation

### Requirements
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install PyQt6 requests
```

### Setup
1. Clone this repository
2. Install requirements: `pip install -r requirements.txt`
3. Configure your API settings (see Configuration section)
4. Run: `python main.py`

## Configuration

### First Time Setup
1. Run the application: `python main.py`
2. Right-click the character → Settings
3. Configure your API provider:
   - **Provider**: Choose "OpenAI Compatible" or "Google Gemini"
   - **API URL**: Your API endpoint
   - **API Key**: Your API key
   - **Model**: Model name (e.g., "gpt-4", "gemini-1.5-flash")
   - **System Prompt**: Customize the AI's personality

### API Configuration Examples

**OpenAI Compatible:**
- API URL: `https://api.openai.com/v1/chat/completions`
- Model: `gpt-4` or `gpt-3.5-turbo`

**Google Gemini:**
- API URL: `https://generativelanguage.googleapis.com/v1beta`
- Model: `gemini-1.5-flash` or `gemini-1.5-pro`

### Configuration File
Settings are automatically saved to `config.json` (excluded from git for security).

Example `config.json` structure:
```json
{
  "system_prompt": "You are a helpful AI assistant. Write in FIRST PERSON POV. Use 'I' instead of 'Fu Weijun'. Be friendly, concise, and engaging in your responses.",
  "provider": "OpenAI Compatible",
  "api_url": "https://api.openai.com/v1/chat/completions",
  "api_key": "your-api-key-here",
  "model_name": "gpt-4"
}
```

## Usage

### Basic Interaction
1. **Start**: The character appears docked at the bottom-right corner
2. **Chat**: Left-click to open/close the chat window
3. **Move**: Click and drag to move the character around
4. **Settings**: Right-click → Settings to configure API and persona
5. **Exit**: Right-click → Exit to close the application

### Advanced Features
- **Magnetic Docking**: Drag near the bottom-right corner to auto-dock
- **Conversation Memory**: The AI remembers your entire conversation
- **Custom Persona**: Define the AI's personality in the system prompt
- **Unicode Support**: Chat in any language with full emoji support

## Technical Details

### Architecture
- **UI Framework**: PyQt6 for cross-platform desktop application
- **HTTP Client**: Python requests library for reliable cross-platform API communication
- **Threading**: QThread for non-blocking API requests
- **Encoding**: UTF-8 with proper Unicode support for international languages

### File Structure
```
MyOnly/
├── main.py          # Main application file
├── config.json      # Configuration (auto-generated, git-ignored)
├── fu_full.png      # Full-body character image
├── fu_half.png      # Half-body character image (docked mode)
├── .gitignore       # Git ignore rules
└── README.md        # This file
```

### System Requirements
- **OS**: Windows, macOS, or Linux
- **Python**: 3.8+
- **Dependencies**: PyQt6, requests
- **Network**: Internet connection for API calls

## Troubleshooting

### Common Issues

**"Connection failed" or network errors**
- Check your internet connection
- Verify the API URL is correct and accessible
- Some networks may block certain API endpoints

**"API Key not configured"**
- Right-click → Settings and enter your API credentials
- Ensure the API URL and key are correct for your provider

**"Unicode/International characters not displaying"**
- The application handles Unicode automatically
- Ensure your API provider supports Unicode responses

**"Application crashes on API call"**
- Check your internet connection
- Verify API credentials and endpoint URL
- Check console output for detailed error messages

### Debug Mode
The application prints detailed debug information to the console, including:
- API request/response details
- Threading status
- Error messages and stack traces

## Security Notes

⚠️ **Important**: Never commit your `config.json` file to version control as it contains your API keys.

The `.gitignore` file is configured to exclude:
- `config.json` (contains API keys)
- Python cache files
- Environment files
- IDE and OS temporary files

## License

This project is provided as-is for educational and personal use.

## Contributing

Feel free to submit issues and enhancement requests!

---

**Enjoy your AI desktop companion! 🤖✨**