
from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def dashboard():
    return render_template("dashboard.html")


@app.route("/network-map")
def network_map():
    return render_template("network_map.html")


@app.route("/devices")
def devices():
    return render_template("devices.html")


@app.route("/discovery")
def discovery():
    return render_template("discovery.html")


@app.route("/monitoring")
def monitoring():
    return render_template("monitoring.html")


@app.route("/alerts")
def alerts():
    return render_template("alerts.html")


@app.route("/settings")
def settings():
    return render_template("settings.html")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
