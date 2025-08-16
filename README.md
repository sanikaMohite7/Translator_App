# Language Translator Web Application

A simple web-based language translator application that allows users to translate text between multiple languages using the Google Translate API.

## Features
- Translate text between multiple languages
- Auto-detect source language
- Swap between source and target languages
- Responsive design that works on desktop and mobile devices
- Real-time translation as you type

## Prerequisites
- Python 3.6 or higher
- pip (Python package installer)

## Installation

1. Clone the repository or download the source code
2. Navigate to the project directory
3. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## Running the Application

1. Start the Flask development server:
   ```
   python app.py
   ```
2. Open your web browser and go to:
   ```
   http://127.0.0.1:5000/
   ```

## Usage
1. Enter or paste the text you want to translate in the left text area
2. Select the source language (or leave as "Detect Language" for auto-detection)
3. Select the target language
4. The translation will appear automatically as you type
5. Use the swap button (⇄) to quickly switch between source and target languages

## Supported Languages
- English
- Spanish
- French
- German
- Italian
- Portuguese
- Russian
- Chinese (Simplified)
- Japanese
- Korean
- Arabic
- Hindi

## License
This project is open source and available under the [MIT License](LICENSE).

## Acknowledgments
- [Google Translate API](https://pypi.org/project/googletrans/)
- [Flask](https://flask.palletsprojects.com/)
- [Bootstrap](https://getbootstrap.com/)
