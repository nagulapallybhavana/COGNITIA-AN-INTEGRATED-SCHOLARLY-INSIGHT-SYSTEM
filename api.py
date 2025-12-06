from flask import Flask, jsonify
import sqlite3

app = Flask(__name__)

import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "rms.db")

@app.route('/api/result/<roll_no>', methods=['GET'])
def get_result(roll_no):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT name, course, marks FROM result WHERE roll = ?", (roll_no,))
    row = cursor.fetchone()
    conn.close()

    if row:
        return jsonify({
            "roll": roll_no,
            "name": row[0],
            "course": row[1],
            "marks": row[2]
        })
    else:
        return jsonify({"error": "Result not found"}), 404

if __name__ == '__main__':
    app.run(debug=True)
