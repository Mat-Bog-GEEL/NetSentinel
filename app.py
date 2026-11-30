
from flask import Flask, render_template, abort

app = Flask(__name__)


# Temporary site data
sites = {
    1: {
        "name": "Headquarters",
        "devices": 32,
        "online": 32,
        "uplinks": 2,
        "uplinks_online": 2,
        "rx": 124,
        "tx": 48
    },
    2: {
        "name": "Operations",
        "devices": 24,
        "online": 24,
        "uplinks": 2,
        "uplinks_online": 2,
        "rx": 86,
        "tx": 32
    },
    3: {
        "name": "Remote Office",
        "devices": 18,
        "online": 17,
        "uplinks": 2,
        "uplinks_online": 1,
        "rx": 42,
        "tx": 16
    },
    4: {
        "name": "Data Center",
        "devices": 12,
        "online": 12,
        "uplinks": 2,
        "uplinks_online": 2,
        "rx": 218,
        "tx": 94
    }
}


# Global Dashboard
@app.route("/")
def global_dashboard():
    return render_template(
        "global_dashboard.html",
        sites=sites,
        username="Admin"
    )


# Available site pages
site_pages = {
    "dashboard": "dashboard.html",
    "network-map": "network_map.html",
    "devices": "devices.html",
    "discovery": "discovery.html",
    "monitoring": "monitoring.html",
    "alerts": "alerts.html",
    "settings": "settings.html"
}


# Site-specific navigation
@app.route("/site/<int:site_id>/<page>")
def site_page(site_id, page):

    site = sites.get(site_id)

    if site is None or page not in site_pages:
        abort(404)

    return render_template(
        site_pages[page],
        site=site,
        site_id=site_id,
        active_page=page
    )

@app.route("/inter-site-topology")
def inter_site_topology():
    return render_template(
        "inter_site_topology.html",
        username="Admin",
        sites=sites
    )

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
