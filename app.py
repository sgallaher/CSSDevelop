from flask import Flask, render_template, request

app = Flask(__name__)
app.debug = True

@app.route('/')
def index():
    cards=['sample1', 'sample2', 'sample3', 'sample4', 'sample5', 'sample6']
    return render_template('index.html', cards=cards)