
from flask import Flask, render_template
import socket

app = Flask(__name__)

def get_local_ip():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as connection:
            connection.connect(("8.8.8.8" , 80))
            return connection.getsockname()[0]
    except OSError:
        return "Unavailable"

@app.route("/")
def home(): 
    return render_template("index.html", local_ip = get_local_ip())

if __name__ == "__main__":
    app.run(debug=True)