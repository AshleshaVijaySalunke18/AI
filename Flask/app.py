# -*- coding: utf-8 -*-
"""
Created on Thu Mar 26 16:41:29 2026

@author: Ashlesha
"""
from flask import Flask
#Imports the Flask class from the Flask package

app = Flask(__name__)
#Creates a Flask application (WSGI app)

#__name__ tells Flask where to look for files (templates, static, etc.)

@app.route("/")
#This is a decorator
#Maps URL / → function below
def home():
    return "Hello, World!"
    #Function that handles request
    #RETUREN RESPONES (STRING SHOW IN BROWSER)

if __name__ == "__main__":
    app.run(debug=True)
    
#run the server
#debug= true auto reloade + error details


