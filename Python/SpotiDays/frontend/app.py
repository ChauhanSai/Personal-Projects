from flask import Flask, render_template

import sys
import os
# Add the project root directory to the python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend import curate

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/curate')
def curate():
    return render_template('curate.html')

@app.route('/api/get_playlist', methods=['POST'])
def get_playlist():
    return curate.getPlaylist()

if __name__ == '__main__':
    app.run(debug=True, port=5001)
