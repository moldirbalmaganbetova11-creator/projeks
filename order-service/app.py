from flask import Flask
app = Flask(_name_)

@app.route("/")
def home():
    return "Order Service OK"