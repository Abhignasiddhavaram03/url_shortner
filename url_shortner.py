from flask import Flask, request, redirect
import random, string

app = Flask(__name__)

# Temporary database
db = {}

# Generate short code
def generate_code():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=6))

# API to shorten URL
@app.route('/shorten', methods=['POST'])
def shorten():
    long_url = request.json['url']
    code = generate_code()
    db[code] = long_url
    return {"short_url": f"http://127.0.0.1:5000/{code}"}

# Redirect to original URL
@app.route('/<code>')
def redirect_url(code):
    if code in db:
        return redirect(db[code])
    return "URL not found"

# Run app
if __name__ == '__main__':
    app.run(debug=True)