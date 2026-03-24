from flask import Flask
from controllers.complaint_controller import complaint_bp

app = Flask(__name__)

# Register blueprint
app.register_blueprint(complaint_bp)

@app.route("/")
def home():
    return {"message": "Football Academy AI System Running 🚀"}

if __name__ == "__main__":
    app.run(debug=True)