from flask import Flask, request, jsonify
from app.hit_rate_monitor.hit_rate_monitor import hitrate_monitor_blueprint
from dotenv import load_dotenv
import os


app = Flask(__name__)
app.register_blueprint(hitrate_monitor_blueprint)

if __name__ == '__main__':
    dotenv_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), '.env')
    load_dotenv(dotenv_path)
    app.run(debug=True, host='0.0.0.0', port=5001)
