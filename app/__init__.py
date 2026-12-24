from flask import Flask, render_template, request

from .catalog import load_catalog, search

EXAMPLES = [("Cola Classic (Boycotté)", "Cola Classic"), ("Activia — Danone", "Activia — Danone"), ("Boga Cidre (Non boycotté)", "Boga Cidre")]


def create_app():
    app = Flask(__name__)
    catalog = load_catalog()

    @app.get("/")
    def index():
        query = request.args.get("q", "").strip()[:80]
        product = search(catalog, query) if query else None
        alternatives = []
        if product and product["boycott"]:
            alternatives = catalog["alternatives"].get(product["category"], [])
        return render_template("index.html", query=query, product=product,
                               alternatives=alternatives, examples=EXAMPLES,
                               products=catalog["products"])

    @app.get("/health")
    def health():
        return {"status": "ok"}

    @app.after_request
    def secure_headers(response):
        response.headers["Content-Security-Policy"] = (
            "default-src 'self'; form-action 'self'; frame-ancestors 'none'; base-uri 'none'")
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "no-referrer"
        return response

    return app
