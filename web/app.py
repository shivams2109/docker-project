from flask import Flask
import os
import psycopg2

app = Flask(__name__)

# Get the database connection URL from the environment
DB_URL = os.environ.get("DATABASE_URL")

def get_db_connection():
    return psycopg2.connect(DB_URL)

@app.route("/")
def show_pets():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT name, species FROM pets;")
        pets = cur.fetchall()
        cur.close()
        conn.close()

        pet_list = "<ul>" + "".join([f"<li>{name} the {species}</li>" for name, species in pets]) + "</ul>"
        return f"<h1>Pets</h1>{pet_list}"

    except Exception as e:
        return f"<p>Error connecting to database: {e}</p>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
