from flask import Flask, request, jsonify
import os, requests
app = Flask(__name__)
@app.route('/')
def home():
    return "<h1>NOVA+ ONLINE</h1><p>Salut! Eu sunt NOVA+. Scrie-mi ceva:</p><form action='/chat' method='post'><input name='msg'><button>Trimite</button></form>"
@app.route('/chat', methods=['POST'])
def chat():
    m = request.form.get('msg') or request.json.get('msg','')
    try:
        r = requests.post('https://api.groq.com/openai/v1/chat/completions', headers={'Authorization': 'Bearer ' + os.environ.get('GROQ_API_KEY',''), 'Content-Type': 'application/json'}, json={'model': 'llama-3.3-70b-versatile', 'messages': [{'role': 'system', 'content': 'Tu esti NOVA+, prietenos, vorbesti romana.'}, {'role': 'user', 'content': m}]}, timeout=30)
        rep = r.json()['choices'][0]['message']['content']
    except:
        rep = "Te-am auzit: " + m
    return rep
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
