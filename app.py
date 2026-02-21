from flask import Flask
from flask import jsonify, redirect
from flask import render_template
from flask import request

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('home.html')

@app.route('/about')
def about():
    return render_template("about.html")


@app.route('/user/<name>')
def show_user(name):
    return f"<h1>Hi, {name}</h1>"

@app.route('/data')
def show_data():

    data = {
        'name': 'Cedric',
        'email': 'cedric@example.com'
    }

    return jsonify(data)

@app.route('/old_page')
def redirect_route():
    return redirect('/')




@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        # I can access form data
        name = request.form['name']
        email = request.form['email']

        return render_template("contact.html", name=name)


    return render_template("contact.html")


if __name__ == "__main__":
    app.run(debug=True)