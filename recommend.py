import json
from collections import Counter


def load_config():
    with open("config.json", "r", encoding="utf-8") as file:
        return json.load(file)


def matches_config(video, config):
    categories = config["categories"]
    channels = config["channels"]
    min_duration = config["min_duration"]
    max_duration = config["max_duration"]

    if categories:
        if not any(category in categories for category in video["categories"]):
            return False

    if channels:
        if video["channel_id"] not in channels:
            return False

    if min_duration > 0:
        if video["duration_seconds"] < min_duration:
            return False

    if max_duration > 0:
        if video["duration_seconds"] > max_duration:
            return False

    return True


def diversify_recommendations(video_scores, limit=10, max_per_category=4):
    recommendations = []
    category_counts = Counter()

    # First pass: prefer high-scoring videos
    for item in video_scores:
        video = item["video"]

        categories = video["categories"]

        # Skip this video if all its categories already reached the limit
        if categories and all(
            category_counts[category] >= max_per_category
            for category in categories
        ):
            continue

        recommendations.append(item)

        # Count the categories used by this recommendation
        for category in categories:
            category_counts[category] += 1

        if len(recommendations) >= limit:
            break

    return recommendations


def get_recommendations():
    with open("videos.json", "r", encoding="utf-8") as file:
        videos = json.load(file)
    with open("user_data.json", "r", encoding="utf-8") as file:
        user_data = json.load(file)

    # print(f"Videos in dataset: {len(videos)}")
    # print(f"Liked videos: {len(user_data['liked_videos'])}")
    # print(f"Disliked videos: {len(user_data['disliked_videos'])}")
    # print(f"Watched videos: {len(user_data['watched_videos'])}")

    config_data = load_config()
    active_profile = config_data["active_profile"]
    config = config_data["profiles"][active_profile]

    category_scores = Counter()
    query_scores = Counter()

    # User's interests
    for video in videos:
        if video["id"] in user_data["liked_videos"]:
            for category in video["categories"]:
                category_scores[category] += 3 
            for query in video["queries"]:
                query_scores[query] += 2
        
        elif video["id"] in user_data["disliked_videos"]:
            for category in video["categories"]:
                category_scores[category] -= 2 
            for query in video["queries"]:
                query_scores[query] -= 1
            

    print("\nUser interests:")

    for category, score in category_scores.items():
        print(" " + f"{category}:{score}")

    # Top recs
    video_scores = []
    for video in videos:
        if not matches_config(video, config):
            continue
        
        if video["id"] in user_data["watched_videos"]:
            continue
        if video["id"] in user_data["disliked_videos"]:
            continue
        
        score = 0
        reasons = []

        for category in video["categories"]:
            category_score = category_scores[category]
            score += category_score
            if category_score > 0: reasons.append(category)
        for query in video["queries"]:
            query_score = query_scores[query]
            score += query_score
            if query_score > 0: reasons.append(query)

        video_scores.append({
            "video": video,
            "score": score,
            "reasons": reasons
        })

    video_scores.sort(
        key=lambda item: (
            item["score"], 
            item["video"]["view_count"]
        ),
        reverse=True
    )

    # print("\nTop recommendations:")

    # for item in video_scores[:10]:
    #     video = item["video"]

    #     print(
    #         f"{item['score']} | " 
    #         f"{video['title']} | "
    #         f"{video['view_count']}")
            #f"{video['id']} | "
            #f"categories: {video['categories']} | "
            #f"queries: {video['queries']} | ")
    
    return diversify_recommendations(video_scores)