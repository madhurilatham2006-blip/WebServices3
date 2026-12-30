from flask import Flask
app=Flask(__name__)
@app.route('/')
def home():
  return "wekcome to cloud computing lab"
app.run()
