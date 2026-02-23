from flask import Flask
from flask_cors import CORS
# from routes.quiz_routes import quiz_bp
from routes.user_routes import user_bp

app = Flask(__name__)
CORS(app)

# app.register_blueprint(quiz_bp, url_prefix="/api")
app.register_blueprint(user_bp, url_prefix="/api")

if __name__ == "__main__":
    app.run(debug=True, port=5000)
