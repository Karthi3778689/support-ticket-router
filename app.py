"""
Flask Application Entry Point
-------------------------------
Exposes the multi-agent Support Ticket Router as a web application.

Routes:
    GET  /            -> Renders the frontend UI
    POST /route        -> Accepts ticket text, runs it through the
                          Orchestrator, returns JSON report
    GET  /samples       -> Returns sample ticket texts for demo purposes
"""

import os
import json
from flask import Flask, request, jsonify, render_template

from orchestrator import Orchestrator

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, "..", "frontend")

app = Flask(
    __name__,
    template_folder=os.path.join(FRONTEND_DIR, "templates"),
    static_folder=os.path.join(FRONTEND_DIR, "static"),
)

orchestrator = Orchestrator()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/route", methods=["POST"])
def route_ticket():
    data = request.get_json(silent=True) or {}
    ticket_text = data.get("ticket_text", "")

    result = orchestrator.route_ticket(ticket_text)
    return jsonify(result)


@app.route("/samples", methods=["GET"])
def samples():
    sample_path = os.path.join(BASE_DIR, "..", "sample_data", "sample_tickets.json")
    with open(sample_path, "r") as f:
        return jsonify(json.load(f))


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
