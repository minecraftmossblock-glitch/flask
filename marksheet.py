from flask import Flask 
import os
import logging

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)  # Enable logs

@app.route('/')
def home():
    secret = os.getenv("MY_SECRET", "No secret set")
    app.logger.info(f"Secret shown: {secret}")  # Log the secret info
    return f"Secret is: {secret}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
