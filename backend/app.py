import os
from dotenv import load_dotenv
from flask import Flask, request
from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
load_dotenv()

uri = os.getenv("MONGO_URI")

# Create a new client and connect to the server
client = MongoClient(uri, server_api=ServerApi('1'))
# create db and collection
db = client.test
collection = db['flask_collection']

# create app instance
app = Flask(__name__)

# create route to get arguments from submit action in rendered html template
@app.route('/submit', methods=['POST'])
def submit():
    # fetch form data as a json
    form_data = request.get_json()

    # insert form data into MongoDB
    collection.insert_one(form_data)

    return f"Hi {form_data.get('name')}! Your data has been submitted successfully."

# create route for showing all data in collection
@app.route('/api')
def api():
    # fetch all documents from MongoDB
    data = list(collection.find())
    data = [{'name': doc.get('name', 'N/A'),'email': doc.get('email', 'N/A')} for doc in data]  # Convert ObjectId to string
    return {'data':data}

if __name__ == '__main__':
    app.run(port = 9000, debug=True)