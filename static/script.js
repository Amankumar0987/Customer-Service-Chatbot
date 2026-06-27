function appendMessage(message, className) {
    const chatBox = document.getElementById("chat-box");

    const messageDiv = document.createElement("div");
    messageDiv.className = className;
    messageDiv.innerHTML = message;

    chatBox.appendChild(messageDiv);

    // Auto Scroll
    chatBox.scrollTop = chatBox.scrollHeight;
}

function sendMessage() {

    const input = document.getElementById("message");
    const message = input.value.trim();

    if (message === "") return;

    // Show user message
    appendMessage(message, "user-message");

    input.value = "";

    // Show typing...
    const chatBox = document.getElementById("chat-box");

    const typing = document.createElement("div");
    typing.className = "bot-message";
    typing.id = "typing";
    typing.innerHTML = "🤖 Typing...";
    chatBox.appendChild(typing);

    chatBox.scrollTop = chatBox.scrollHeight;

    // Send to Flask
    fetch("/get", {
        method: "POST",
        headers: {
            "Content-Type": "application/x-www-form-urlencoded"
        },
        body: "message=" + encodeURIComponent(message)
    })
    .then(response => response.json())
    .then(data => {

        // Remove typing message
        document.getElementById("typing").remove();

        // Show bot reply
        appendMessage("🤖 " + data.response, "bot-message");
    });
}

// Press Enter to send
function handleKey(event) {

    if (event.key === "Enter") {
        sendMessage();
    }

}