from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text

app=Flask(__name__)

  
@app.route('/')
def home():
    return 'Hello World!'

if __name__ == "__main__":
    app.run(debug=True)