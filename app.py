
app = Flask(__name__)


@app.route('/')
def home():
    return "Hello World!"


@app.route('/nome')
def nome():
    return "Sara Tidal"  

if __name__ == '__main__':
    app.run(debug=True)