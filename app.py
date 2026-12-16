from flask import Flask, render_template
import socket
from network_engine import get_domain_ip()

app = Flask(__name__)gi

@app.route('/')
def index():
        return render_template("index.html")

@app.route('/network/dns')
def dns():
        result = get_domain_ip("google.com")
        print(result)

if __name__ == "__main__":
    app.run(debug=True)