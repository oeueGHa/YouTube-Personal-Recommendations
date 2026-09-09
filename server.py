import json

from flask import Flask, jsonify, request
from flask_cors import CORS

from recommend import get_recommendations


app = Flask(__name__)
CORS(app)


@app.route("/recommendations")
def recommendations():
    video_scores = get_recommendations()
    results = []

    for item in video_scores[:10]:
        video = item["video"]

        results.append({
            "id": video["id"],
            "title": video["title"],
            "score": item["score"],
            "reasons": item["reasons"],
            "thumbnail": video["thumbnail"],
        })
    
    return jsonify(results)


@app.route("/feedback", methods=["POST"])
def feedback():
    data = request.json

    video_id = data["video_id"]
    action = data["action"]

    with open("user_data.json", "r", encoding="utf-8") as file:
        user_data = json.load(file)
    
    if action == "like":
        if video_id not in user_data["liked_videos"]:
            user_data["liked_videos"].append(video_id)

        if video_id in user_data["disliked_videos"]:
            user_data["disliked_videos"].remove(video_id)

    elif action == "dislike":
        if video_id not in user_data["disliked_videos"]:
            user_data["disliked_videos"].append(video_id)

        if video_id in user_data["liked_videos"]:
            user_data["liked_videos"].remove(video_id)
            
    elif action == "watched":
        if video_id not in user_data["watched_videos"]:
            user_data["watched_videos"].append(video_id)

    with open("user_data.json", "w", encoding="utf-8") as file:
        json.dump(user_data, file, ensure_ascii=False, indent=4)
    
    return jsonify({"status": "ok"})


app.run(debug=True)