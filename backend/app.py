from flask import Flask, jsonify
from db import get_connection
import random

app = Flask(__name__)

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
    app.run(debug=True, port=5000)
