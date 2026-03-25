import joblib
from flask import Flask,request,jsonify,url_for,render_template
import pandas as pd
import numpy as np

app=Flask(__name__)
model=joblib.load(open('model.pkl','rb'))

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/predict_api',methods=['POST'])
def predict_api():
    data=request.json['data']
    print(data)
    new_data=np.array(list(data.values())).reshape(1,-1)
    print(new_data)
    output=model.predict(new_data)
    print({'Prediction':'Fraud' if output[0]==1 else 'Not Fraud'})
    return jsonify({'Prediction':'Fraud' if output[0]==1 else 'Not Fraud'})

@app.route('/predict',methods=['POST'])
def predict():
    #data=[float(x) for x in request.form.values()]
    data=request.get_json()['data']
    #print(request.form)
    #print(request.form.values())
    print(data)
    new_data=np.array(list(data.values())).reshape(1,-1)
    print(new_data)
    output=model.predict(new_data)
    result= 'Fraud' if output[0]==1 else 'Not Fraud'
    print(result)
    return render_template("home.html",prediction_text=f"This is {result}")

if __name__ == "__main__":
#if __name__ == "__main__":
    print("running flask")
    app.run(debug=True)