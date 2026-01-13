from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@app.route('/result', methods=['POST'])
def result():
    identity =  request.form['name']
    email =  request.form['email']
    message =  request.form['message']
    return render_template('result.html',name = identity, email = email, message = message )

if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True)
