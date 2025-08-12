from flask import Flask, render_template, request, redirect, url_for
from flask_pymongo import PyMongo
from bson.objectid import ObjectId
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)

# MongoDB connection (with database name included)
app.config["MONGO_URI"] = "mongodb+srv://Aakash:Aakash2525@cluster.wunhqsc.mongodb.net/Aakash"

# Initialize Mongo connection
mongo = PyMongo(app)

# Home Page
@app.route("/")
def index():
    exams = mongo.db.santa.find()  # collection name is santa
    return render_template("index.html", exams=exams)

# Admin Page - Add Exam
@app.route("/admin", methods=["GET", "POST"])
def admin():
    if request.method == "POST":
        exam = {
            "subject": request.form["subject"],
            "date": request.form["date"],
            "time": request.form["time"],
            "hall": request.form["hall"]
        }
        mongo.db.santa.insert_one(exam)  # collection name is santa
        return redirect(url_for("admin"))

    exams = mongo.db.santa.find()
    return render_template("admin.html", exams=exams)

# View Timetable
@app.route("/timetable")
def timetable():
    exams = mongo.db.santa.find()
    return render_template("timetable.html", exams=exams)

# Generate Hall Ticket
@app.route("/hall_ticket/<exam_id>")
def hall_ticket(exam_id):
    try:
        exam = mongo.db.santa.find_one({"_id": ObjectId(exam_id)})
        if not exam:
            return "Hall ticket not found", 404
    except:
        return "Invalid exam ID", 400

    return render_template("hall_ticket.html", exam=exam)

if __name__ == "__main__":
    app.run(debug=True)
