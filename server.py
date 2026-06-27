from flask import Flask, jsonify, request
from test_sound import play_frequency


# 1. Initialize the application instance
app = Flask(__name__)


# 2. Define a GET endpoint to return data
@app.route('/api/sound', methods=['GET'])
def get_sound():

    final_host = int(request.host[10:-5])

    play_frequency(final_host*4, 1)
    return "show", 200

# 3. Run the local development server
if __name__ == '__main__':
    app.run(host='0.0.0.0',debug=True)
