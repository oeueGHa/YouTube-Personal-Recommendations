fetch("http://127.0.0.1:5000/recommendations")
    .then(response => response.json())
    .then(videos => {
        const container = document.getElementById("recommendations");

        container.innerHTML = ""; // removes viscera of initial HTML fillings

        videos.forEach(video => {
            const element = document.createElement("div");

            // Interface's design
            element.innerHTML = `
                <p>
                    <strong>${video.score}</strong>
                    <a href="https://www.youtube.com/watch?v=${video.id}" target="_blank"
                    data-id="${video.id}"
                    class="video-link">
                        ${video.title}
                    </a>
                    <button data-id="${video.id}" data-action="like">Like</button>
                    <button data-id="${video.id}" data-action="dislike">Dislike</button>
                </p>
            `;

            container.appendChild(element);
        });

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
    })


    .catch(error => {
        document.getElementById("recommendations").textContent =
            "Could not connect to recommendation server.";
        
        console.error(error);
    });


function sendFeedback(videoId, action) {
    fetch("http://127.0.0.1:5000/feedback", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            video_id: videoId,
            action: action
        })
    });
}