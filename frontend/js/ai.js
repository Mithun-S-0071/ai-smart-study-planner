function addMessage(text, type) {
    const chatBox = document.getElementById("chatBox");

    const msg = document.createElement("div");
    msg.classList.add("message");

    if (type === "user") {
        msg.classList.add("user");
    } else {
        msg.classList.add("ai");
    }

    // preserve line breaks from AI responses
    msg.innerHTML = text.replace(/\n/g, "<br>");

    chatBox.appendChild(msg);
    chatBox.scrollTop = chatBox.scrollHeight;
}


async function sendMessage() {
    const input = document.getElementById("userInput");
    const message = input.value.trim();

    if (!message) return;

    // show user message
    addMessage(message, "user");
    input.value = "";

    const chatBox = document.getElementById("chatBox");

    // typing indicator
    const typing = document.createElement("div");
    typing.classList.add("message", "ai");
    typing.innerText = "Typing...";
    chatBox.appendChild(typing);

    chatBox.scrollTop = chatBox.scrollHeight;

    try {
        // get currently selected subject
        const currentSubject =
            localStorage.getItem("selectedSubject") || "General Study";

        const res = await fetch("http://127.0.0.1:5001/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message,
                subject: currentSubject
            })
        });

        const data = await res.json();

        // remove typing indicator
        if (chatBox.contains(typing)) {
            chatBox.removeChild(typing);
        }

        // proper response handling
        if (data.reply) {
            addMessage(data.reply, "ai");
        } 
        else if (data.error) {
            addMessage("! " + data.error, "ai");
        } 
        else {
            addMessage("! Unexpected response from AI server.", "ai");
        }

    } catch (error) {
        if (chatBox.contains(typing)) {
            chatBox.removeChild(typing);
        }

        addMessage(
            "! Unable to connect to AI server. Report to developer.",
            "ai"
        );

        console.error("AI Error:", error);
    }
}


// Enter key support
document.getElementById("userInput").addEventListener("keypress", function (e) {
    if (e.key === "Enter") {
        sendMessage();
    }
});