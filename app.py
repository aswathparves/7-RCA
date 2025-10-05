from flask import Flask, jsonify
import random, time

app = Flask(__name__)

@app.route('/')
def home():
    return "Welcome to the Buggy App!"

@app.route('/api/data')
def get_data():
    time.sleep(1)
    if random.choice([True, False]):
        raise Exception("Random failure occurred!")
    return jsonify({"message": "Data loaded successfully"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8082)
