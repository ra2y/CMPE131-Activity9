from flask import Flask, render_template, request, redirect, url_for, session, flash, make_response

app = Flask(__name__)
app.secret_key = "dev-secret-key"

LISTINGS = [
    {
        "id": 1,
        "title": "Sunny Studio in the City Center",
        "price": 120,
        "location": "San Francisco, CA",
        "beds": 1,
        "baths": 1,
        "rating": 4.7,
        "img": "https://images.unsplash.com/photo-1505693416388-ac5ce068fe85?q=80&w=1600&auto=format&fit=crop",
        "desc": "A bright, modern studio steps from amazing coffee and transit."
    },
    {
        "id": 2,
        "title": "Cozy Mountain Cabin",
        "price": 180,
        "location": "Truckee, CA",
        "beds": 2,
        "baths": 1,
        "rating": 4.9,
        "img": "https://images.unsplash.com/photo-1482192596544-9eb780fc7f66?q=80&w=1600&auto=format&fit=crop",
        "desc": "Rustic charm with a wood-burning stove and starry nights."
    },
    {
        "id": 3,
        "title": "Beachfront Bungalow",
        "price": 240,
        "location": "Santa Barbara, CA",
        "beds": 3,
        "baths": 2,
        "rating": 4.8,
        "img": "https://images.unsplash.com/photo-1505691723518-36a5ac3b2a59?q=80&w=1600&auto=format&fit=crop",
        "desc": "Wake up to ocean views and walk straight to the sand."
    },
    {
        "id": 4,
        "title": "Designer Loft with Skyline Views",
        "price": 210,
        "location": "Los Angeles, CA",
        "beds": 1,
        "baths": 1,
        "rating": 4.6,
        "img": "https://images.unsplash.com/photo-1493809842364-78817add7ffb?q=80&w=1600&auto=format&fit=crop",
        "desc": "Polished loft space, rooftop access, and near trendy restaurants."
    },
]


def get_listing(listing_id: int):
    return next((l for l in LISTINGS if l["id"] == listing_id), None)


@app.context_processor
def inject_user():
    user_name = request.cookies.get("user")
    if user_name:
        return {"current_user": {"name": user_name}}
    return {"current_user": None}

@app.route("/")
def home():
    return render_template("home.html", listings=LISTINGS[:3])


@app.route("/listings")
def listings():
    q = request.args.get("q", "").strip().lower()
    results = LISTINGS
    if q:
        results = [l for l in LISTINGS if q in l["title"].lower() or q in l["location"].lower()]
    return render_template("listings.html", listings=results, q=q)


@app.route("/listing/<int:listing_id>")
def listing_detail(listing_id):
    listing = get_listing(listing_id)
    if not listing:
        flash("Listing not found.")
        return redirect(url_for("listings"))
    return render_template("listing_detail.html", listing=listing)


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        if username:
            resp = make_response(redirect(url_for("dashboard")))
            resp.set_cookie("user", username)
            return resp
        else:
            return render_template("login.html", error="Please enter a username.")
    return render_template("login.html")


@app.route("/logout")
def logout():
    resp = make_response(redirect(url_for("home")))
    resp.set_cookie("user", "", expires=0)
    return resp


@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        flash("Please log in to access your dashboard.")
        return redirect(url_for("login"))

    bookings = [
        {"listing": LISTINGS[1], "check_in": "2025-11-15", "check_out": "2025-11-18", "status": "Confirmed"},
        {"listing": LISTINGS[0], "check_in": "2026-01-05", "check_out": "2026-01-07", "status": "Pending"},
    ]
    saved = [LISTINGS[2], LISTINGS[3]]

    return render_template("dashboard.html", bookings=bookings, saved=saved)


if __name__ == "__main__":
    app.run(debug=True)