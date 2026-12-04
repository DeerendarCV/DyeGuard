from flask import Flask, render_template, request,session,redirect,url_for
import mysql.connector

app = Flask(__name__)

app.secret_key="DyeGuardSecretKey2026"

HISTORY_PASSWORD="18/11/2008"


# MYSQL DATABASE CONNECTION
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="18/11/2008",
        database="DyeGuard_AI"
    )

@app.route("/")
def home():
    return render_template("index.html")
@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")
@app.route("/problems")
def problems():
    return render_template("problems.html")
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

        except mysql.connector.Error as error:
            message = f"Database error: {error}"

        finally:
            if 'cursor' in locals():
                cursor.close()
            if 'connection' in locals() and connection.is_connected():
                connection.close()

    return render_template(
        "monitoring.html",
        submitted_data=submitted_data,
        message=message
    )

@app.route("/history-login",methods=["GET","POST"])
def history_login():
    if request.method=="POST":
        password=request.form.get("password")
        if password==HISTORY_PASSWORD:
            session["history_access"]=True
            return redirect(url_for("history"))
        else:
            return render_template(
                "history_login.html",
                error="Incorrect password! Try again."
            )
    return render_template("history_login.html")

@app.route("/history")
def history():

    if not session.get("history_access"):
        return redirect(url_for("history_login"))
    connection=get_db_connection()
    cursor=connection.cursor(dictionary=True)
    cursor.execute("SELECT *  FROM Monitoring_data")
    records=cursor.fetchall()
    cursor.close()
    connection.close()

    return render_template("history.html",records=records)


if __name__ == "__main__":
    app.run(debug=True)
