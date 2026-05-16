from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

@app.route('/proxy/gemini', methods=['POST'])
def proxy_gemini():
    try:
        data = request.json
        api_key = data.get('api_key')
        payload = data.get('payload')
        
        url = f'https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent'
        response = requests.post(
            url,
            params={'key': api_key},
            json=payload,
            timeout=30
        )
        
        return jsonify(response.json()), response.status_code
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})

@app.route('/', methods=['GET'])
def home():
    return jsonify({'service': 'Gemini Proxy', 'status': 'active'})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)
