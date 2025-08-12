from flask import Flask, render_template, request, jsonify
import os
from gtts import gTTS
import time
from PIL import Image, ImageDraw, ImageFont
import subprocess

app = Flask(__name__)

# Create a directory for the output files if it doesn't exist
if not os.path.exists("static/outputs"):
    os.makedirs("static/outputs")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/tts', methods=['POST'])
def tts():
    text = request.json.get('text')
    if not text:
        return jsonify({'error': 'No text provided'}), 400

    try:
        tts = gTTS(text=text, lang='en')
        timestamp = int(time.time())
        filename = f'tts_{timestamp}.mp3'
        filepath = os.path.join('static', 'outputs', filename)
        tts.save(filepath)
        return jsonify({'file': f'/{filepath}'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/tti', methods=['POST'])
def tti():
    text = request.json.get('text')
    if not text:
        return jsonify({'error': 'No text provided'}), 400

    try:
        img = Image.new('RGB', (400, 100), color = (255, 255, 255))
        d = ImageDraw.Draw(img)
        try:
            font = ImageFont.truetype("arial.ttf", 15)
        except IOError:
            font = ImageFont.load_default()
        d.text((10,10), text, fill=(0,0,0), font=font)

        timestamp = int(time.time())
        filename = f'tti_{timestamp}.png'
        filepath = os.path.join('static', 'outputs', filename)
        img.save(filepath)
        return jsonify({'file': f'/{filepath}'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/ttv', methods=['POST'])
def ttv():
    text = request.json.get('text')
    if not text:
        return jsonify({'error': 'No text provided'}), 400

    try:
        timestamp = int(time.time())
        filename = f'ttv_{timestamp}.wav'
        filepath = os.path.join('static', 'outputs', filename)
        subprocess.run(['espeak', '-w', filepath, text])
        return jsonify({'file': f'/{filepath}'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True)
