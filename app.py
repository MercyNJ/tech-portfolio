import os

from flask import Flask, render_template

app = Flask(__name__)


@app.context_processor
def inject_static_version():
    """Cache-bust static files: append the file's last-modified time to its URL,
    so browsers fetch a fresh copy whenever the file changes."""
    def static_version(filename):
        try:
            return int(os.path.getmtime(os.path.join(app.static_folder, filename)))
        except OSError:
            return 0
    return dict(static_version=static_version)


@app.after_request
def add_security_headers(response):
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    return response

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=False)