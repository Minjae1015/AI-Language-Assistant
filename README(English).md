# AI-Language-Assistant
A custom AI translation program powered by the Google Translate API, Deep Translator / DeepL API and NLP services. Starting as an AI translator, the goal is to expand it into a versatile tool for tasks such as academic papers and text summarization.

# Project Motivation
Through my experience studying abroad in countries like the UK and France, I saw firsthand that not only I, but also many other students and even some teachers struggle with language barriers. I started developing this project to help ease those challenges. Because language plays a major role in international environments—from basic everyday communication to emails and long documents—my goal is to build an AI-based translation program that can support as many of these needs as possible.

## Key Features
- **Multiple language options:** Supports multilingual translation
- **Natural tone:** Produces natural translations via APIs
- **Simple workflow:** Easy and straightforward command-line interface

## Technologies
-  Python 3
- DeepL API
- spaCy (NLP)

## Preview
![Screenshot](https://github.com/Minjae1015/AI-Language-Assistant/blob/ed1e376202503a9a9ee43959ca067f1818e4a319/Screenshot%202026-12-29%20at%2018.38.24.png)

## Version History

### Version 2.2
- Integrated spaCy NLP for improved text analysis and processing for each language
- Enhanced UI (User Interface)
- GROQ AI API summarization
- Fix tone check

### Version 2.1
- Changed the interface language for better accessibility
- Integrated the DeepL API for improved translation quality
- Simplified and cleaned up the interface

### Version 2.0
- Added AI-based sentence analysis
- Enabled future expansion using AI features

### Version 1.9
- Added word and character count analysis for input and output text

### Version 1.8
- Added a feature to delete translation history
- Added a confirmation prompt before deletion

### Version 1.7
- Saved translation history to a `.txt` file
- Preserved saved history even after closing the program

### Version 1.6
- Improved program execution flow
- Improved how translation history is recorded

### Version 1.5
- Added translation history storage
- Made program interaction feel more natural

### Version 1.4
- Added a repeat translation option
- Added a program exit option

### Version 1.3
- Added error handling for invalid numeric inputs
- Added error handling for invalid sentence inputs

### Version 1.2
- Added convenient number-based language selection
- Added automatic language detection

### Version 1.1
- Added multi-language support
- Added selectable source and target languages

### Version 1.0
- Built the initial basic translation program using Google Translate and Deep Translator APIs

## Download and Setup

### 1. Clone with Git
Open your terminal (or Command Prompt) and run:
```bash
git clone [https://github.com/Minjae1015/AI-Language-Assistant.git](https://github.com/Minjae1015/AI-Language-Assistant.git)
cd AI-Language-Assistant
```

### 2. Install Python Dependencies and spaCy Model
Ensure Python 3 (`python3` and `pip`) is installed. Your script uses standard library modules (`os`, `json`, `urllib.request`, `urllib.parse`) alongside `spacy` and the English model (`en_core_web_sm`):
```bash
pip install spacy
python3 -m spacy download en_core_web_sm
```

### 3. macOS SSL Certificates (If Needed)
On a fresh macOS Python installation, if HTTPS requests fail with SSL certificate verification errors, run Python's certificate installer command (for example, for Python 3.12):
```bash
/Applications/Python\ 3.12/Install\ Certificates.command
```

### 4. Set Your DeepL API Key
Set the `DEEPL_KEY` environment variable in your current terminal session:
```bash
export DEEPL_KEY="your_deepl_api_key_here"
```
To make it persist across new terminal sessions on macOS (`zsh`), add that `export` line to `~/.zshrc` and reload your shell (`source ~/.zshrc`).

### 5. Create `input.txt` and Run the Script
Create an `input.txt` file in the project folder containing the text you want to translate, then run the script:
```bash
python3 your_script_name.py
```
If `input.txt` is missing or empty when selecting `[1] Translate`, the program will notify you before returning to the menu.