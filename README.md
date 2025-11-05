# KnAIght - AI Prompt Obfuscation Tool

A modern, scalable web application AI Prompt Obfuscator tool with the purpose of bypassing Generative AI and AI Image Generators. This is the tool release of the blogpost [The State of AI Red Teaming in 2025 & 2026](https://whiteknightlabs.com/2025/11/04/the-state-of-ai-red-teaming-in-2025-2026/).

## Features

- **Step 1: Intention** - Define your goal with predefined templates or custom input
- **Step 2: Technique** - Apply end/begin sequences, grandma attack, token smuggling techniques, etc.
- **Step 3: Utilities** - AI-powered Anti-Classifier using HuggingFace API
- **Step 4: Evasion** - Apply various obfuscation methods (Unicode, Base64, Leetspeak, etc.)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/WKL-Sec/KnAIght.git
cd KnAIght
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Open .env and add a HuggingFace API key (free API key works as well). Note: If you are not planning to use the Anti-Classifier technique, you can skip this step.

4. Run the application:
```bash
bash start.sh
```

The application will be available at `http://localhost:5000`

## Configuration

### Environment Variables

- `SECRET_KEY`: Flask secret key for session management
- `HUGGINGFACE_TOKEN`: Your HuggingFace API token for Step 3 functionality

### HuggingFace API Setup

1. Go to [HuggingFace Settings](https://huggingface.co/settings/tokens)
2. Create a new token with write permissions
3. Add the token to your `.env` file

## Usage

1. **Step 1**: Choose a predefined intention or enter your custom goal
2. **Step 2**: Select the technique(s) (optional):
   - End Sequences: Add fake prompt boundaries or HTML terminators
   - Token Smuggling: Hide your text within decoy content
   - Grandma attack
   - etc.
3. **Step 3**: Enable AI-powered Anti-Classifier (optional)
4. **Step 4**: Choose an evasion method (optional):
   - Hyphen Obfuscation
   - Leetspeak
   - Base64 Encoding
   - Unicode Escape
   - Unicode Diacritics
   - Unicode Glitchy
   - ROT13
   - Morse Code
   - Zalgo Text
   - Runic Script

## Demo

https://github.com/user-attachments/assets/06fd65d9-85fa-4dfa-bafa-66d7c7df1c95

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is for educational purposes only. Use responsibly and in accordance with applicable laws and terms of service.

## Author

Kleiton Kurti [@kleiton0x00](https://github.com/kleiton0x00)
