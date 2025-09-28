from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "secret123"

# ================== Simple Student Database ==================
students = {
    "1BI21CS001": {
        "password": "pass123",
        "name": "Shashankan",
        "sem": 5,
        "subjects": [
            {"code": "CS501", "absent": 3, "fine": 1500},
            {"code": "CS502", "absent": 1, "fine": 500},
            {"code": "CS503", "absent": 4, "fine": 2000},
            {"code": "CS504", "absent": 0, "fine": 0},
        ],
    },
    "1BI21CS002": {
        "password": "pass456",
        "name": "Sneha R",
        "sem": 5,
        "subjects": [
            {"code": "CS501", "absent": 0, "fine": 0},
            {"code": "CS502", "absent": 2, "fine": 100},
            {"code": "CS503", "absent": 1, "fine": 50},
            {"code": "CS504", "absent": 4, "fine": 200},
        ],
    },
}

# ================== Routes ==================

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        usn = request.form["usn"]
        password = request.form["password"]

        if usn in students and students[usn]["password"] == password:
            session["usn"] = usn
            return redirect(url_for("dashboard"))
        else:
            return render_template("login.html", error="Invalid USN or Password")
    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    if "usn" not in session:
        return redirect(url_for("login"))
    usn = session["usn"]
    student = students[usn]
    return render_template("dashboard.html", usn=usn, student=student)

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

if __name__ == "__main__":
    app.run(debug=True)
