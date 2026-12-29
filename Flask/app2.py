# -*- coding: utf-8 -*-
"""
Created on Thu Mar 26 17:43:40 2026

@author: Ashlesha
"""


from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>Hello, World!</h1>"

@app.route("/user/<name>")
def user(name):
    return f"Hello, {name}"

if __name__ == "__main__":
    app.run(debug=True)