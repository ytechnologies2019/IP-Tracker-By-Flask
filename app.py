from flask import Flask, request, jsonify, render_template
import requests

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ip_lookup', methods=['POST'])
def ip_lookup():
    ip = request.form.get('ip')
    if not ip:
        return jsonify({'error': 'No IP provided'}), 400

    try:
        response = requests.get(f'https://ipwho.is/{ip}')
        data = response.json()
        return jsonify(data)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)