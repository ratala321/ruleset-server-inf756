from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/")
def index():
  return jsonify([
    {
      "id": 101,
      "name": "default ruleset",
      "description": "",
      "servorTick": 1000,
      "maxSimulationTime": 60000,
      "objectRules": [
        {
          "type": 0,
          "hunger": 10
        }
      ]
    }
  ]), 200