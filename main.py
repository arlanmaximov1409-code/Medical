from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/virus")
def virus():
    return render_template("virus.html")
    
@app.route("/meds")
def meds():
    return render_template("meds.html")

app.run(debug=True)