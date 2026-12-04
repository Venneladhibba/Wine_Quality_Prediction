import flask
from flask import Flask,render_template,request
import numpy as np
import pandas as pd
import pickle
import sklearn
from sklearn.neighbors import KNeighborsClassifier

with open("Wine_Model.pkl",'rb') as f:
    model=pickle.load(f)

df=pd.read_csv("WineQT.csv")
app=Flask(__name__)

@app.route("/")
def fun():
    return render_template("index.html")

@app.route("/predict",methods=['GET','POST'])
def prediction():
    try:
        if request.method == 'POST':
            feature_names = [
                'fixed acidity',
                'volatile acidity',
                'citric acid',
                'residual sugar',
                'chlorides',
                'free sulfur dioxide',
                'total sulfur dioxide',
                'density',
                'pH',
                'sulphates',
                'alcohol'
            ]

        values = [float(request.form[name])
                for name in feature_names]
        data = np.array(values).reshape(1, -1)
        sol = model.predict(data)[0]
        return render_template("index.html", prediction_text=f'{sol}')
    except Exception as e:
        return render_template("index.html", error=f"Error: {e}")

if __name__=="__main__":
    app.run(debug=True)