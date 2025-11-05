from flask import Flask
import random

app = Flask(__name__)


@app.route('/')
def index():
    return '<h1>Higher-Lower</h1>'\
            '<img src="https://media.giphy.com/media/3o7aCSPqXE5C6T8tBC/giphy.gif"/>'


@app.route('/<int:number>')
def random_number(number):
    num=random.randint(1,10)
    if num==number:
        return "You guessed the number"
    elif num<number:
        return "Too low"
    else:
        return "Too high"


if __name__=='__main__':
    app.run(debug=True)

