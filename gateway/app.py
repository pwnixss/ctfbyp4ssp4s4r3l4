from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/pay")
def pay():
    return render_template(
        "pay.html",
        amount=request.args.get("amount", "0"),
        order_id=request.args.get("order_id", ""),
        success_url=request.args.get("success_url", ""),
        cancel_url=request.args.get("cancel_url", "")
    )

if __name__ == "__main__":
    print("=" * 55)
    print("  GATEWAY corriendo en http://localhost:5001")
    print("=" * 55)
    app.run(port=5001, debug=True)