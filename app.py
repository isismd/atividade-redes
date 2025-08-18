from flask import Flask, jsonify, render_template
from flask_cors import CORS
from db import get_connection
import random

app = Flask(__name__)
CORS(app)

@app.route("/")
def index():
    return render_template('index.html')

@app.route("/joke", methods=["GET"])
def get_random_joke():
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT id, texto FROM piadas")
        rows = cur.fetchall()
        cur.close()
        conn.close()

        if not rows:
            return jsonify({"error": "Nenhuma piada encontrada"}), 404

        joke = random.choice(rows)
        return jsonify({"id": joke[0], "texto": joke[1]})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5000)
