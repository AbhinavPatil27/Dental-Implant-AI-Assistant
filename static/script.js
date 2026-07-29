// =========================
// Dental Implant Chatbot
// =========================

const userInput = document.getElementById("userInput");
const chatBox = document.getElementById("chat-box");

// Press Enter to send
userInput.addEventListener("keypress", function (event) {

    if (event.key === "Enter") {
        sendMessage();
    }

});

// Add message to chat
function addMessage(message, sender) {

    chatBox.innerHTML += `
        <div class="${sender}-message">
            ${message}
        </div>
    `;

    chatBox.scrollTop = chatBox.scrollHeight;

}

// Send message to Flask
async function sendMessage() {

    const message = userInput.value.trim();

    if (message === "") return;

    addMessage(message, "user");

    userInput.value = "";

    try {

        const response = await fetch("/get_response", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: message
            })

        });

        const data = await response.json();

        addMessage(data.response, "bot");

    }

    catch (error) {

        console.error(error);

        addMessage("⚠️ Server error. Please try again.", "bot");

    }

}



// =========================
// Whisper Voice Recording
// =========================

let mediaRecorder;
let audioChunks = [];

async function startVoice() {

    try {

        const stream = await navigator.mediaDevices.getUserMedia({
            audio: true
        });

        audioChunks = [];

        mediaRecorder = new MediaRecorder(stream);

        alert("🎤 Speak now... Recording for 5 seconds.");

        mediaRecorder.start();

        mediaRecorder.ondataavailable = function(event) {

            audioChunks.push(event.data);

        };


        mediaRecorder.onstop = async function() {

            const audioBlob = new Blob(audioChunks, {
                type: "audio/webm"
            });

            const formData = new FormData();

            formData.append(
                "audio",
                audioBlob,
                "voice.webm"
            );

            try {

                const response = await fetch("/voice", {

                    method: "POST",

                    body: formData

                });

                const data = await response.json();

                userInput.value = data.text;

                sendMessage();

            }

            catch (error) {

                console.error(error);

                alert("Voice processing failed.");

            }

        };


        setTimeout(() => {

            mediaRecorder.stop();

            stream.getTracks().forEach(track => track.stop());

        }, 5000);

    }

    catch (error) {

        console.error(error);

        alert("Cannot access microphone.");

    }

}