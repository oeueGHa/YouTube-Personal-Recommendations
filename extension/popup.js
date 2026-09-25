function loadProfiles() {
    fetch("http://127.0.0.1:5000/profiles")
        .then(response => response.json())
        .then(data => {
            const select = document.getElementById("profile-select");

            select.innerHTML = "";

            for (const [id, profile] of Object.entries(data.profiles)) {
                const option = document.createElement("option");

                option.value = id;
                option.textContent = profile.name;

                if (id === data.active_profile) {
                    option.selected = true;
                }

                select.appendChild(option);
            }
        })
        .catch(error => {
            console.error("Profile error:", error);
        });
}


function changeProfile(profileId) {
    fetch(`http://127.0.0.1:5000/profiles/${profileId}`, {
        method: "POST"
    })
        .then(response => response.json())
        .then(data => {
            console.log("Profile changed:", data.active_profile);

            loadRecommendations();
        })
        .catch(error => {
            console.error("Profile change error:", error);
        });
}


function loadRecommendations() {
    fetch("http://127.0.0.1:5000/recommendations")
        .then(response => response.json())
        .then(videos => {
            const container = document.getElementById("recommendations");

            container.innerHTML = ""; // removes viscera of initial HTML fillings

            videos.forEach(video => {
                const element = document.createElement("div");

                element.className = "video-card";

                // Interface's design
                element.innerHTML = `
                    <a href="https://www.youtube.com/watch?v=${video.id}" 
                        target="_blank"
                        data-id="${video.id}"
                        class="video-link">

                        <img
                            src="${video.thumbnail}"
                            class="thumbnail"
                            alt="${video.title}"
                        >
                    </a>
                    
                    <div class="video-content">
                        <a href="https://www.youtube.com/watch?v=${video.id}" 
                            target="_blank"
                            data-id="${video.id}"
                            class="video-title">
                            ${video.title}
                        </a>

                        <div class="score">
                            <strong>Score: ${video.score}</strong>
                            </div>

                        <div class="reason">
                                ${getReasonText(video.reasons)}
                        </div>

                        <button data-id="${video.id}" data-action="like">Like</button>
                        <button data-id="${video.id}" data-action="dislike">Dislike</button>
                    </div>
                `;

                container.appendChild(element);
            });

           addEventListeners()
        })


        .catch(error => {
            document.getElementById("recommendations").textContent =
                "А коннекта 👉👈 не будет, чмо 🫵😁.";
            
            console.error(error);
        });
}


function getReasonText(reasons) {
    if (reasons.length === 0) {return "Recommended for you";}

    return `Because you liked: ${reasons.join(", ")}`;
}



function addEventListeners() {
    document.querySelectorAll(".video-link").forEach(link => {
        link.addEventListener("click", () => {
            sendFeedback(link.dataset.id, "watched");
        });
    });

    document.querySelectorAll("button").forEach(button => {
        button.addEventListener("click", () => {
            sendFeedback(
                button.dataset.id,
                button.dataset.action
            );
        });
    });
}


function sendFeedback(videoId, action) {
    console.log("Sending feedback:", videoId, action);
    
    fetch("http://127.0.0.1:5000/feedback", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            video_id: videoId,
            action: action
        })
    })
        .then(response => {
            console.log("Feedback response:", response.status);
            return response.json();
        })
        .then(data => {
            console.log("Feedback saved:", data.status);
            loadRecommendations()
        })
        .catch(error => {
            console.error("Feedback error:", error);
        });
}


document
    .getElementById("profile-select")
    .addEventListener("change", event => {
        changeProfile(event.target.value);
    });


loadProfiles()
loadRecommendations()


