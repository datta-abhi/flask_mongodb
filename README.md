# Flask MongoDB Project

A simple web application built with Flask and MongoDB, featuring a frontend for user signup and a backend API for data storage and retrieval.

## Project Structure

- `backend/`: Contains the Flask backend API that interacts with MongoDB.
  - `app.py`: Backend application with routes for submitting data and fetching API data.
- `frontend/`: Contains the Flask frontend application.
  - `app.py`: Frontend application that renders the signup form and communicates with the backend.
  - `templates/index.html`: HTML template for the signup form.
- `.env`: Environment file containing MongoDB URI.
- `.venv/`: Python virtual environment.

## Prerequisites

- Python 3.x
- MongoDB (running locally or a MongoDB Atlas account)
- Virtual environment (already set up in `.venv/`)

Set up your MongoDB URI in `.env`:
   ```
   MONGO_URI=mongodb://localhost:27017/your-database
   ```
   Or use MongoDB Atlas URI if using cloud MongoDB.

## Usage

1. In a new terminal, start the frontend server:
   ```
   cd frontend
   python app.py
   ```
   The frontend will run on `http://localhost:8000`.

2. Start the backend server:
    ```
    cd backend
    python app.py
    ```
    The backend will run on `http://localhost:9000`.

3. Open your browser and go to `http://localhost:8000` to access the signup form.

4. Submit the form to store data in MongoDB.

5. Access the API endpoint at `http://localhost:9000/api` to view stored data.

## API Endpoints

### Backend

- `POST /submit`: Accepts JSON data and stores it in MongoDB.
- `GET /api`: Returns all stored data as JSON.

### Frontend

- `GET /`: Renders the signup form.
- `POST /submit`: Submits form data to the backend.

## Technologies Used

- Flask: Web framework for Python.
- MongoDB: NoSQL database.
- HTML: For the frontend template.