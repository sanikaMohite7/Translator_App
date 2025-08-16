from flask import Flask, render_template, request, jsonify
from googletrans import Translator

app = Flask(__name__)
translator = Translator()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/translate', methods=['POST'])
def translate_text():
    try:
        data = request.get_json()
        text = data.get('text', '')
        src_lang = data.get('source', 'auto')
        dest_lang = data.get('target', 'en')
        
        if not text.strip():
            return jsonify({'error': 'No text provided'}), 400
            
        translation = translator.translate(text, src=src_lang, dest=dest_lang)
        
        return jsonify({
            'original': text,
            'translated': translation.text,
            'src_lang': translation.src,
            'dest_lang': translation.dest
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
