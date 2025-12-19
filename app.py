from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/colors')
def colors():
    return render_template('colors.html')

@app.route('/typography')
def typography():
    return render_template('typography.html')

@app.route('/layouts')
def layouts():
    return render_template('layouts.html')

@app.route('/magic')
def magic():
    return render_template('magic.html')

if __name__ == '__main__':
    app.run(debug=True)
