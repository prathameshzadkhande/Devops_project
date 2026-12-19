from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hellow from Jenkinns from CI/CD Pipeline Running on Docker and EC2 SErver"

if __name__=="__main__":
    app.run(host="0.0.0.0",port=5000)
    
