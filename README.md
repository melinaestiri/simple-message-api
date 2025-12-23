# simple-message-api
A simple API that receives a text message and returns a JSON response


## Features
- POST endpoint to send a text message
- Returns the received message and a mock response
- Simple and clear structure

## Usage

### FastAPI
1. Install dependencies:
```bash
pip install fastapi uvicorn
Run the server:
uvicorn main:app --reload
and send a POST request to /message with JSON body
