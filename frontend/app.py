import requests
from flask import Flask, render_template, request
from datetime import date

# define backend url
BACKEND_URL = "http://localhost:9000"

# create app instance
app = Flask(__name__)

# # create route for basic home page
# @app.route('/')
# def home():
#     return "Welcome to Flask Webservice!"

# create route for rendering html template
@app.route('/')
def home():
    today = date.today().strftime("%B %d, %Y")
    return render_template('index.html', today=today)

# create route to get arguments from submit action in rendered html template
@app.route('/submit', methods=['POST'])
def submit():
    # fetch form data as a dictionary
    form_data = request.form.to_dict()

    # send form data to backend using POST request
    response = requests.post(f"{BACKEND_URL}/submit", json=form_data)

    return f"Hi {form_data.get('name')}! Your data has been submitted successfully."

# create route for showing name and age
@app.route('/info/<name>/<age>')
def info(name, age):
    # url syntax: http://127.0.0.1:5000/info/Abhi/15
    age_after_10yrs = int(age)+10
    if int(age) < 18:
        return "You are a minor"
    else:
        info_dict = {"name": name,
                    "age": age,
                    "age_after 10 years": age_after_10yrs
                    }
        return info_dict   

# create route for business info using request args
@app.route('/business')    
def business():
    # url syntax: http://127.0.0.1:5000/business?name=Abhi&email=abhi@gmail.com
    name = request.values.get('name')
    email = request.values.get('email')
    phone = request.values.get('phone')
    business_info = {"name": name,
                    "email": email,
                    "phone": int(phone)
                    }
    return business_info

if __name__ == '__main__':
    app.run(port = 8000, debug=True)