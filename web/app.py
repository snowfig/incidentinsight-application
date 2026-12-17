from urllib.error import URLError
from urllib.request import ProxyHandler, build_opener

from flask import Flask, jsonify, send_from_directory

app = Flask(__name__, static_folder=None)

# Temporary connection test. The VM's private IP is dynamically allocated.
API_HEALTH_URL = "http://10.10.1.4:8001/health"


@app.get("/")
def index():
    return send_from_directory(".", "index.html")


@app.get("/backend-health")
def backend_health():
    try:
        # Connect directly over the VNet, without an HTTP proxy.
        opener = build_opener(ProxyHandler({}))
        with opener.open(API_HEALTH_URL, timeout=5) as response:
            if response.status != 200:
                return jsonify({"api_reachable": False}), 502

        return jsonify({"api_reachable": True})
    except (URLError, TimeoutError, OSError):
        return jsonify({"api_reachable": False}), 502