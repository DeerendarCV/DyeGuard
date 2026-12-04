import os
from flask import Flask, render_template, request, session, redirect, url_for
import mysql.connector

app = Flask(__name__)

# FLASK SECURITY SETTINGS
app.secret_key = os.getenv("SECRET_KEY")

HISTORY_PASSWORD = os.getenv("HISTORY_PASSWORD")


# MYSQL DATABASE CONNECTION
def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("MYSQLHOST"),
        user=os.getenv("MYSQLUSER"),
        password=os.getenv("MYSQLPASSWORD"),
        database=os.getenv("MYSQLDATABASE"),
        port=int(os.getenv("MYSQLPORT", 3306))
    )


# HOME PAGE
@app.route("/")
def home():
    return render_template("index.html")


# DASHBOARD PAGE
@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


# PROBLEMS PAGE
@app.route("/problems")
def problems():
    return render_template("problems.html")


# MONITORING PAGE
@app.route("/monitoring", methods=["GET", "POST"])
def monitoring():

    submitted_data = None
    message = None

    if request.method == "POST":

        submitted_data = {
            "sample_id": request.form.get("sample_id"),
            "ph": request.form.get("ph"),
            "temperature": request.form.get("temperature"),
            "tds": request.form.get("tds"),
            "cod": request.form.get("cod"),
            "bod": request.form.get("bod")
        }

        connection = None
        cursor = None

        try:
            connection = get_db_connection()
            cursor = connection.cursor()

            sql = """
                INSERT INTO Monitoring_data
                (sample_id, ph, temperature, tds, cod, bod)
                VALUES (%s, %s, %s, %s, %s, %s)
            """

            values = (
                submitted_data["sample_id"],
                float(submitted_data["ph"]),
                float(submitted_data["temperature"]),
                float(submitted_data["tds"]),
                float(submitted_data["cod"]),
                float(submitted_data["bod"])
            )

            cursor.execute(sql, values)
            connection.commit()

            message = "Measurements saved successfully!"

        except (mysql.connector.Error, ValueError) as error:
            message = f"Error: {error}"

        finally:
            if cursor:
                cursor.close()

            if connection and connection.is_connected():
                connection.close()

    return render_template(
        "monitoring.html",
        submitted_data=submitted_data,
        message=message
    )


# HISTORY LOGIN PAGE
@app.route("/history-login", methods=["GET", "POST"])
def history_login():

    if request.method == "POST":

        password = request.form.get("password")

        if password == HISTORY_PASSWORD:
            session["history_access"] = True
            return redirect(url_for("history"))

        else:
            return render_template(
                "history_login.html",
                error="Incorrect password! Try again."
            )

    return render_template("history_login.html")


# HISTORY PAGE
@app.route("/history")
def history():

    if not session.get("history_access"):
        return redirect(url_for("history_login"))

    connection = None
    cursor = None

    try:
        connection = get_db_connection()

        cursor = connection.cursor(dictionary=True)

        cursor.execute("SELECT * FROM Monitoring_data")

        records = cursor.fetchall()

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()

    return render_template(
        "history.html",
        records=records
    )


# LOGOUT
@app.route("/logout")
def logout():

    session.pop("history_access", None)

    return redirect(url_for("home"))


# APPLICATION START
if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )
