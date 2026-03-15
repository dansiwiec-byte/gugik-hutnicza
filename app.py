from flask import Flask, request, Response, send_from_directory
import urllib.request, urllib.parse, os

app = Flask(__name__, static_folder='static')

GUGIK = "https://integracja.gugik.gov.pl/cgi-bin/KrajowaIntegracjaCenNieruchomosci"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; GUGiK-Proxy/1.0)",
    "Referer": "https://mapy.geoportal.gov.pl/"
}

@app.route("/")
def index():
    return send_from_directory("static", "index.html")

@app.route("/gugik")
def proxy():
    qs = request.query_string.decode("utf-8")
    target = f"{GUGIK}?{qs}"
    try:
        req = urllib.request.Request(target, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = resp.read()
            ct = resp.headers.get("Content-Type", "text/plain")
        r = Response(data, status=200, content_type=ct)
        r.headers["Access-Control-Allow-Origin"] = "*"
        return r
    except Exception as e:
        r = Response(str(e), status=502, content_type="text/plain")
        r.headers["Access-Control-Allow-Origin"] = "*"
        return r

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8765))
    app.run(host="0.0.0.0", port=port)
