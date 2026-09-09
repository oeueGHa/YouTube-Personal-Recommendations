import json
from collections import Counter


def get_recommendations():
    with open("videos.json", "r", encoding="utf-8") as file:
        videos = json.load(file)
    with open("user_data.json", "r", encoding="utf-8") as file:
        user_data = json.load(file)


    # print(f"Videos in dataset: {len(videos)}")
    # print(f"Liked videos: {len(user_data['liked_videos'])}")
    # print(f"Disliked videos: {len(user_data['disliked_videos'])}")
    # print(f"Watched videos: {len(user_data['watched_videos'])}")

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
    
    return video_scores