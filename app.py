from flask import Flask, request

app = Flask(__name__)

VERIFICATION_TOKEN = "abcdefgdbhufnviorgtvefbuhnjtrbhv"

@app.route("/ebay-dl", methods=["GET", "POST"])
def notify():
    if request.method == "GET":
        challenge_code = request.args.get("challenge_code")
        if challenge_code:
            return challenge_code, 200
        return "OK", 200
    
    data = request.json
    print("收到通知:", data)
    
    if data and data.get("verificationToken") == VERIFICATION_TOKEN:
        return "OK", 200
    return "Invalid token", 400

if __name__ == "__main__":
    app.run(port=5000, debug=True)