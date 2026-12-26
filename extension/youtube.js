const SERVER_URL = "http://127.0.0.1:5000";

let currentVideoId = null;


function mountPanel() {
    const videoId = getVideoId();


    if (!videoId) {
        const oldPanel =
            document.getElementById("sexy-saucy-panel");

        if (oldPanel) {
            oldPanel.remove();
        }

        currentVideoId = null;

        return;
    }


    if (videoId === currentVideoId &&
        document.getElementById("sexy-saucy-panel")) {
        return;
    }


    currentVideoId = videoId;


    const oldPanel =
        document.getElementById("sexy-saucy-panel");

    if (oldPanel) {
        oldPanel.remove();
    }


    const metadata =
        document.querySelector("ytd-watch-metadata");


    if (!metadata) {
        return;
    }


    const panel = createPanel();

    metadata.parentNode.insertBefore(
        panel,
        metadata.nextSibling
    );


    sendWatched(videoId);

    loadRecommendations();
}


function getVideoId() {
    const url = new URL(window.location.href);

    if (url.pathname !== "/watch") {
        return null;
    }

    return url.searchParams.get("v");
}


function createPanel() {
    const panel = document.createElement("div");

    panel.id = "sexy-saucy-panel";


    const title = document.createElement("div");

    title.textContent = "Sexy Saucy";
    title.className = "sexy-saucy-title";


    const subtitle = document.createElement("div");

    subtitle.textContent = "Your recommendation layer";
    subtitle.className = "sexy-saucy-subtitle";


    const buttons = document.createElement("div");

    buttons.className = "sexy-saucy-buttons";


    const likeButton = createButton("👍 Like", "like");
    const dislikeButton = createButton("👎 Dislike", "dislike");


    buttons.appendChild(likeButton);
    buttons.appendChild(dislikeButton);


    const message = document.createElement("div");

    message.id = "sexy-saucy-message";


    const recommendationsTitle = document.createElement("div");

    recommendationsTitle.textContent = "Recommended for you";
    recommendationsTitle.className =
        "sexy-saucy-recommendations-title";


    const recommendations = document.createElement("div");

    recommendations.id = "sexy-saucy-recommendations";


    panel.appendChild(title);
    panel.appendChild(subtitle);
    panel.appendChild(buttons);
    panel.appendChild(message);
    panel.appendChild(recommendationsTitle);
    panel.appendChild(recommendations);

    return panel;
}


function createButton(text, action) {
    const button = document.createElement("button");

    button.textContent = text;
    button.className = "sexy-saucy-button";

    button.addEventListener("click", () => {
        sendFeedback(currentVideoId, action);
    });

    return button;
}


function sendFeedback(videoId, action) {
    if (!videoId) {
        return;
    }

    fetch(`${SERVER_URL}/feedback`, {
        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            video_id: videoId,
            action: action
        })
    })
        .then(response => response.json())
        .then(data => {
            console.log("Sexy Saucy feedback:", data.status);

            if (action === "like") {
                showMessage("Liked");
            }

            if (action === "dislike") {
                showMessage("Disliked");
            }

            loadRecommendations();
        })
        .catch(error => {
            console.error("Sexy Saucy feedback error:", error);
        });
}


function showMessage(message) {
    const messageElement = document.getElementById("sexy-saucy-message");

    if (!messageElement) {
        return;
    }

    messageElement.textContent = message;
}


function loadRecommendations() {
    const container = document.getElementById(
        "sexy-saucy-recommendations"
    );

    if (!container) {
        return;
    }


    fetch(`${SERVER_URL}/recommendations`)
        .then(response => response.json())
        .then(videos => {

            container.innerHTML = "";


            for (const video of videos.slice(0, 5)) {
                const card = createRecommendation(video);

                container.appendChild(card);
            }
        })
        .catch(error => {
            console.error(
                "Sexy Saucy recommendation error:",
                error
            );
        });
}


function createRecommendation(video) {
    const card = document.createElement("div");
    card.className = "sexy-saucy-recommendation";


    const link = document.createElement("a");

    link.href = `https://www.youtube.com/watch?v=${video.id}`;
    link.target = "_self";


    const image = document.createElement("img");

    image.src = video.thumbnail;
    image.alt = video.title;


    const title = document.createElement("div");

    title.textContent = video.title;
    title.className = "sexy-saucy-recommendation-title";


    const score = document.createElement("div");

    score.textContent = `Score: ${video.score}`;
    score.className = "sexy-saucy-recommendation-score";


    link.appendChild(image);
    link.appendChild(title);
    link.appendChild(score);

    link.addEventListener("click", () => {
        sendWatched(video.id);
    });


    card.appendChild(link);

    return card;
}


function sendWatched(videoId) {
    if (!videoId) {
        return;
    }

    fetch(`${SERVER_URL}/feedback`, {
        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            video_id: videoId,
            action: "watched"
        })
    })
        .catch(error => {
            console.error("Sexy Saucy watched error:", error);
        });
}


function handleNavigation() {
    setTimeout(() => {
        mountPanel();
    }, 500);
}


window.addEventListener(
    "yt-navigate-finish",
    handleNavigation
);


document.addEventListener(
    "yt-page-data-updated",
    handleNavigation
);


window.addEventListener(
    "load",
    handleNavigation
);


mountPanel()
