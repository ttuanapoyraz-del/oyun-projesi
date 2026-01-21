from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

def veritabani_baslat():
    conn = sqlite3.connect("oyun.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS sayac (
            id INTEGER PRIMARY KEY,
            oyna INTEGER,
            cikis INTEGER
        )
    """)
    cursor.execute("SELECT * FROM sayac")
    if cursor.fetchone() is None:
        cursor.execute("INSERT INTO sayac (oyna, cikis) VALUES (0, 0)")
    conn.commit()
    conn.close()

@app.route("/", methods=["GET", "POST"])
def oyun():
    conn = sqlite3.connect("oyun.db")
    cursor = conn.cursor()

    if request.method == "POST":
        secim = request.form.get("secim")
        if secim == "1":
            cursor.execute("UPDATE sayac SET oyna = oyna + 1")
        elif secim == "2":
            cursor.execute("UPDATE sayac SET cikis = cikis + 1")
        conn.commit()

    cursor.execute("SELECT oyna, cikis FROM sayac")
    oyna, cikis = cursor.fetchone()
    conn.close()

    return render_template("index.html", oyna=oyna, cikis=cikis)

if __name__ == "__main__":
    veritabani_baslat()
    app.run(debug=True)
