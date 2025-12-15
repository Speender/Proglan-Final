from flask import Flask
from flask_cors import CORS
from db import init_db
from controllers.controller import order_bp

app = Flask(__name__)

# EXAM REQUIREMENT: Allow requests from localhost:5173
CORS(app, resources={r"/*": {"origins": "http://localhost:5173"}})

# Initialize Database
init_db()

# Register the Blueprint (Routes)
app.register_blueprint(order_bp, url_prefix='/kopeetearia-api')

if __name__ == '__main__':
    print("Starting structured server on port 8082...")
    app.run(port=8082, debug=True)