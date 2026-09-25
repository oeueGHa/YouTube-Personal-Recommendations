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


@app.route("/profiles")
def profiles():
    with open("config.json", "r", encoding="utf-8") as file:
        config = json.load(file)

    return jsonify({
        "active_profile": config["active_profile"],
        "profiles": config["profiles"]
    })


@app.route("/profiles/<profile_id>", methods=["POST"])
def change_profile(profile_id):
    with open("config.json", "r", encoding="utf-8") as file:
        config = json.load(file)

    if profile_id not in config["profiles"]:
        return jsonify({
            "error": "Profile not found"
        }), 404

    config["active_profile"] = profile_id

    with open("config.json", "w", encoding="utf-8") as file:
        json.dump(config, file, ensure_ascii=False, indent=4)

    return jsonify({
        "status": "ok",
        "active_profile": profile_id
    })


app.run(debug=True)