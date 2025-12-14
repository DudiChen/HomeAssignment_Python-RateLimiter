from flask import request, Blueprint, jsonify
import json
import datetime
import service.hitrate_analyzer as hr_analyzer
from service.hits_db.hits_db_handler import HitsDBHandler
import os

hitrate_monitor_blueprint = Blueprint('hitrate_monitor_blueprint', __name__)

@hitrate_monitor_blueprint.route('/visit', methods=['POST'])
def post_new_visit():
    ######################################
    # NOTE:
    # To edit env vars for testing; set them in your environment via .env file (preferred)
    # or uncomment below lines and set desired values
    # os.environ['interval'] = '10000'
    # os.environ['requestRate'] = '3'
    #####################################
    hit_time = datetime.datetime.now()
    response = {}
    if not is_env_vars_available():
        response["message"] = "ERROR: Internal Server Error [Missing Env. Vars]."
        return jsonify(response), 500

    if request.content_type != "application/json":
        response["message"] = "ERROR: Unsupported content-type."
        return jsonify(response), 400

    body = json.loads(request.data)
    full_url = body.get('url')
    is_throttled = not hr_analyzer.is_request_within_hit_rate(full_url, hit_time)
    response["throttled"] = is_throttled

    return jsonify(response), 200


def is_env_vars_available():
    interval = os.environ.get('interval', None)
    max_rate = os.environ.get('requestRate', None)
    return interval and max_rate
