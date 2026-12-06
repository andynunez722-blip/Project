from flask import Flask, render_template
from pathlib import Path
import sqlite3

app = Flask(__name__)
DB_PATH = Path(__file__).resolve().parent.parent / "database" / "project.db"


def get_db_connection():
    conn = sqlite3.connect(DB_PATH.as_uri() + "?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def index():
    return render_template("index.html", show_records=False)


@app.route("/records")
def records():
    conn = get_db_connection()
    try:
        customers = conn.execute("SELECT * FROM customers").fetchall()
    finally:
        conn.close()

    chart_data = {}
    for customer in customers:
        education = customer["education"]
        chart_data[education] = chart_data.get(education, 0) + 1

    return render_template(
        "index.html",
        show_records=True,
        customers=customers,
        chart_labels=list(chart_data.keys()),
        chart_values=list(chart_data.values())
    )


if __name__ == "__main__":
    app.run(debug=True)