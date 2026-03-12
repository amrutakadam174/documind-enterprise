async function sendMessage() {

    let input = document.getElementById("question");
    let question = input.value.trim();

    if (question === "") return;

    // show user message
    addMessage(question, "user");

    input.value = "";

    try {

        // show loading message
        let loadingMsg = addMessage("Thinking...", "bot");

        let response = await fetch("/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                question: question
            })
        });

        let data = await response.json();

        // remove loading message
        loadingMsg.remove();

        addMessage(data.answer, "bot");

    } catch (error) {

        addMessage("Error connecting to server.", "bot");

        console.error(error);

    }

}


function addMessage(text, type) {

    let chat = document.getElementById("chatBox");

    let message = document.createElement("div");

    message.classList.add("message");
    message.classList.add(type);

    message.innerText = text;

    chat.appendChild(message);

    chat.scrollTop = chat.scrollHeight;

    return message;
}


/* allow ENTER key to send message */

document.getElementById("question").addEventListener("keypress", function(event) {

    if (event.key === "Enter") {
        sendMessage();
    }

});