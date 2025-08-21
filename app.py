import math

from flask import Flask, jsonify, request

from data_loader import load_songs

app = Flask(__name__)


records = load_songs()


@app.route("/")
def health_check():
    return jsonify({"status": "ok"})


@app.route("/songs", methods=["GET"])
def get_songs():
    page = int(request.args.get("page", 1))
    per_page = int(request.args.get("per_page", 10))

    start = (page - 1) * per_page
    end = start + per_page

    paginated_records = records[start:end]

    response = {
        "page": page,
        "per_page": per_page,
        "total": len(records),
        "total_pages": math.ceil(len(records) / per_page),
        "songs": paginated_records,
    }
    return jsonify(response)


@app.route("/songs/title/<string:title>", methods=["GET"])
def get_song_by_title(title):
    for song in records:
        if song["title"].lower() == title.lower():
            return jsonify(song)

    return jsonify({"error": f"No song found with title '{title}'"}), 404


@app.route("/songs/<string:song_id>/rating", methods=["POST"])
def rate_song(song_id):
    song = next((s for s in records if s["id"] == song_id), None)

    if not song:
        return jsonify({"error": f"No song found with id '{song_id}'"}), 404

    data = request.get_json()
    if not data or "rating" not in data:
        return jsonify({"error": "Missing 'rating' in request body"}), 400

    rating = data["rating"]
    if not isinstance(rating, (int, float)) or not (0 <= rating <= 5):
        return jsonify({"error": "Rating must be a number between 0 and 5"}), 400

    song["rating"] = rating
    return jsonify({"message": "Rating updated", "song": song})


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
