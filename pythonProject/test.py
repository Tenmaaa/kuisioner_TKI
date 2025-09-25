from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
  return"<h2>Hello World</h2>"


@app.route('/contact')
def hello2():
  return"<h2>Hello World3</h2>"

if __name__=='__main__':
  app.run(debug=True)