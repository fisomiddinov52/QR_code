from flask import Flask, render_template, request, jsonify
import os
import csv
from datetime import datetime
from zoneinfo import ZoneInfo

app = Flask(__name__)

PAPKA = os.path.dirname(os.path.abspath(__file__))
CSV_FAYL = os.path.join(PAPKA, "davomat.csv")

def bugungi_kelganlar():
    kelganlar = set()
    bugun = datetime.now(ZoneInfo("Asia/Tashkent")).strftime("%Y%m%d")

    if os.path.exists(CSV_FAYL):
        with open(CSV_FAYL, "r", encoding="utfsss-8") as f:
            for qator in csv.reader(f):
                if len(qator) >= 2 and qator[1].startswith(bugun):
                    kelganlar.add(qator[0])

    return kelganlar


@app.route("/")
def bosh_sahifa():
    return render_template("index.html")


@app.route("/scan", methods=["POST"])
def scan():
    data = request.get_json(silent=True) or {}
    ism = str(data.get("ism", "")).strip()

    if not ism:
        return jsonify({"status": "error", "message": "QR kod bo'sh"}), 400

    kelganlar = bugungi_kelganlar()

    if ism in kelganlar:
        return jsonify({
            "status": "exists",
            "message": ism + " allaqachon kelgan"
        })

    vaqt = datetime.now(ZoneInfo("Asia/Tashkent")).strftime("%Y%m%d_%H%M%S")

    with open(CSV_FAYL, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([ism, vaqt])

    return jsonify({
        "status": "success",
        "message": ism + " keldi!",
        "vaqt": vaqt
    })


@app.route("/davomat")
def davomat():
    natija = []

    if os.path.exists(CSV_FAYL):
        with open(CSV_FAYL, "r", encoding="utf-8") as f:
            for qator in csv.reader(f):
                if len(qator) >= 2:
                    natija.append({
                        "ism": qator[0],
                        "vaqt": qator[1]
                    })

    return jsonify(natija)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
