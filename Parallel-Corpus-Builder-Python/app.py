import csv
import os
import uuid
from datetime import datetime

from flask import Flask, flash, redirect, render_template, request, send_file, url_for


app = Flask(__name__)
app.secret_key = "english-dzongkha-corpus-builder"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CORPUS_FILE = os.path.join(BASE_DIR, "corpus.csv")

FIELDNAMES = [
    "id",
    "direction",
    "english_sentence",
    "dzongkha_sentence",
    "created_at",
]

DIRECTIONS = [
    "English to Dzongkha",
    "Dzongkha to English",
]


def clean_text(text):
    """Remove extra spaces while keeping Unicode text safe."""
    return " ".join(str(text or "").strip().split())


def ensure_corpus_file():
    if not os.path.exists(CORPUS_FILE):
        with open(CORPUS_FILE, "w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()


def read_corpus():
    ensure_corpus_file()
    with open(CORPUS_FILE, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)


def write_corpus(rows):
    with open(CORPUS_FILE, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(rows)


def filter_corpus(rows, search_text, direction_filter):
    search_text = clean_text(search_text).lower()

    filtered_rows = []
    for row in rows:
        english_sentence = row.get("english_sentence", "").lower()
        dzongkha_sentence = row.get("dzongkha_sentence", "").lower()
        matches_search = (
            not search_text
            or search_text in english_sentence
            or search_text in dzongkha_sentence
        )
        matches_direction = (
            not direction_filter or row.get("direction") == direction_filter
        )

        if matches_search and matches_direction:
            filtered_rows.append(row)

    return filtered_rows


@app.route("/")
def index():
    search_text = request.args.get("search", "")
    direction_filter = request.args.get("direction", "")

    if direction_filter and direction_filter not in DIRECTIONS:
        direction_filter = ""

    rows = read_corpus()
    filtered_rows = filter_corpus(rows, search_text, direction_filter)

    return render_template(
        "index.html",
        pairs=filtered_rows,
        total_pairs=len(rows),
        visible_pairs=len(filtered_rows),
        directions=DIRECTIONS,
        search_text=search_text,
        direction_filter=direction_filter,
    )


@app.route("/add", methods=["POST"])
def add_pair():
    english_sentence = clean_text(request.form.get("english_sentence"))
    dzongkha_sentence = clean_text(request.form.get("dzongkha_sentence"))
    direction = request.form.get("direction", DIRECTIONS[0])

    if direction not in DIRECTIONS:
        flash("Please choose a valid translation direction.", "error")
        return redirect(url_for("index"))

    if not english_sentence or not dzongkha_sentence:
        flash("Both English Sentence and Dzongkha Sentence are required.", "error")
        return redirect(url_for("index"))

    rows = read_corpus()
    rows.append(
        {
            "id": str(uuid.uuid4()),
            "direction": direction,
            "english_sentence": english_sentence,
            "dzongkha_sentence": dzongkha_sentence,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }
    )
    write_corpus(rows)

    flash("Sentence pair added successfully.", "success")
    return redirect(url_for("index"))


@app.route("/delete/<pair_id>", methods=["POST"])
def delete_pair(pair_id):
    rows = read_corpus()
    remaining_rows = [row for row in rows if row.get("id") != pair_id]

    if len(remaining_rows) == len(rows):
        flash("Sentence pair was not found.", "error")
    else:
        write_corpus(remaining_rows)
        flash("Sentence pair deleted successfully.", "success")

    return redirect(url_for("index"))


@app.route("/download")
def download_corpus():
    ensure_corpus_file()
    return send_file(
        CORPUS_FILE,
        mimetype="text/csv; charset=utf-8",
        as_attachment=True,
        download_name="corpus.csv",
    )


if __name__ == "__main__":
    ensure_corpus_file()
    app.run(host="127.0.0.1", port=5000, debug=True)
