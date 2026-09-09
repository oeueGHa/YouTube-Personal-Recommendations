import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("YOUTUBE_API_KEY")

if not API_KEY:
    raise RuntimeError("YOUTUBE_API_KEY not found in .env")

MAX_VIDEOS = 1000
RESULTS_PER_QUERY = 50

# Search query
query_groups = {
    "bodybuilding": [
        "powerlifting",
        "exercises",
        "muscles",
        "gym",
    ],

    "afghanistan": [
        "afghanistan",
        "afghanistan women",
        "afghanistan food",
    ],

    "cats": [
        "russian kitten",
        "kawai kitten",
        "old cats",
        "strange cats",
        "funny cats",
        "dead cats",
    ],
}


def parse_duration(duration):
    duration = duration.replace("PT", "")

    hours = 0
    minutes = 0
    seconds = 0

    if "H" in duration:
        hours, duration = duration.split("H")
        hours = int(hours)

    if "M" in duration:
        minutes, duration = duration.split("M")
        minutes = int(minutes)

    if "S" in duration:
        seconds = int(duration.replace("S", ""))

    return hours * 3600 + minutes * 60 + seconds

def search_videos(query):
    url = "https://www.googleapis.com/youtube/v3/search"

    params = {
        "part": "snippet",
        "q": query,
        "type": "video",
        "maxResults": RESULTS_PER_QUERY,
        "key": API_KEY,
    }

    response = requests.get(url, params=params)

    if response.status_code != 200:
        print(f"YouTube Search API error for '{query}':")
        print(response.text)
        return []

    data = response.json()

    return [
        item["id"]["videoId"]
        for item in data["items"]
    ]

def get_video_details(video_ids):
    url = "https://www.googleapis.com/youtube/v3/videos"

    params = {
        "part": "snippet,statistics,contentDetails",
        "id": ",".join(video_ids),
        "key": API_KEY,
    }

    response = requests.get(url, params=params)

    if response.status_code != 200:
        print("YouTube Videos API error:")
        print(response.text)
        return []

    return response.json()["items"]


# Step 1: Collect video IDs from all queries
video_sources = {}

for category, queries in query_groups.items():

    print()
    print(f"Category: {category}")

    for query in queries:

        if len(video_sources) >= MAX_VIDEOS: break

        print(f"Searching: {query}")
        
        video_ids = search_videos(query)

        # Deduplication of videos
        for video_id in video_ids:

            if video_id not in video_sources:
                video_sources[video_id] = {
                    "categories": [],
                    "queries": []
                }

            if category not in video_sources[video_id]["categories"]:
                video_sources[video_id]["categories"].append(category)

            if query not in video_sources[video_id]["queries"]:
                video_sources[video_id]["queries"].append(query)

print("\n", f"Unique videos found: {len(video_sources)}")


# Step 2: Get detailed information
all_video_ids = list(video_sources.keys())[:MAX_VIDEOS] # just insurance


# YouTube allows up to 50 video IDs per videos.list request.
videos = []
for i in range(0, len(all_video_ids), 50):
    batch = all_video_ids[i:i + 50]

    print(
        f"Getting video details: "
        f"{i + 1}-{min(i + 50, len(all_video_ids))} "
        f"of {len(all_video_ids)}"
    )

    video_details = get_video_details(batch)

    for video in video_details:
        snippet = video["snippet"]
        statistics = video.get("statistics", {})
        content_details = video.get("contentDetails", {})

        duration = parse_duration(
            content_details.get("duration", "PT0S")
        )

        videos.append({
            "id": video["id"],
            "categories": video_sources[video["id"]]["categories"],
            "queries": video_sources[video["id"]]["queries"],
            "title": snippet["title"],
            "thumbnail": f"https://i.ytimg.com/vi/{video["id"]}/hqdefault.jpg",
            "description": snippet["description"],
            "channel": snippet["channelTitle"],
            "channel_id": snippet["channelId"],
            "published_at": snippet["publishedAt"],
            "duration_seconds": duration,
            "view_count": int(statistics.get("viewCount", 0)),
            "like_count": int(statistics.get("likeCount", 0)),
            "comment_count": int(statistics.get("commentCount", 0)),
        })


# Step 3: Build our dataset
with open("videos.json", "w", encoding="utf-8") as file:
    json.dump(videos, file, ensure_ascii=False, indent=4)


print(f"Dataset contains {len(videos)} unique videos")
