from flask import Flask, render_template, request, redirect, session
import uuid

app = Flask(__name__)
app.secret_key = "dev_secret_key"

FLAG = "CTF{p4ym3nt_byp4ss_1s_t00_34sy}"
GATEWAY_URL = "http://localhost:5001"

PRODUCT = {
    "id": 1,
    "name": "Carburador Honda cg titan 150 new",
    "price": 123.456,
    "image": "https://i.ibb.co/svQ98zNg/carburadorxd.jpg"
}

@app.route("/")
def index():
    return render_template("index.html", product=PRODUCT)

@app.route("/add-to-cart")
def add_to_cart():
    session["cart"] = PRODUCT
    return redirect("/cart")

@app.route("/cart")
def cart():
    product = session.get("cart")
    return render_template("cart.html", product=product)

@app.route("/checkout")
def checkout():
    product = session.get("cart")
    if not product:
        return redirect("/")

    order_id = str(uuid.uuid4())[:8]

    success_url = f"http://localhost:5000/success?order_id={order_id}"
    cancel_url = f"http://localhost:5000/"

    gateway_redirect = (
        f"{GATEWAY_URL}/pay"
        f"?amount={product['price']}"
        f"&order_id={order_id}"
        f"&success_url={success_url}"
        f"&cancel_url={cancel_url}"
    )

    return render_template("checkout.html", product=product, gateway_url=gateway_redirect)

@app.route("/success")
def success():
    order_id = request.args.get("order_id")
    return render_template("success.html", flag=FLAG)

if __name__ == "__main__":
    app.run(port=5000, debug=True)