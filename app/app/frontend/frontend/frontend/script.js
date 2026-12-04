const API_URL = window.MOHSIN_API_URL || "";

const textInput = document.getElementById("textInput");
const generateButton = document.getElementById("generateButton");
const languageSelect = document.getElementById("languageSelect");
const voiceSelect = document.getElementById("voiceSelect");
const audioPlayer = document.getElementById("audioPlayer");

generateButton.addEventListener("click", async () => {
    const text = textInput.value.trim();

    if (!text) {
        alert("Please enter text first.");
        return;
    }

    generateButton.disabled = true;
    generateButton.textContent = "Generating...";

    try {
        const response = await fetch(`${API_URL}/generate`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                text: text,
                language: languageSelect.value,
                voice: voiceSelect.value
            })
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || "Voice generation failed.");
        }

        const audioBlob = await response.blob();
        const audioUrl = URL.createObjectURL(audioBlob);

        audioPlayer.src = audioUrl;
        await audioPlayer.play();

    } catch (error) {
        alert("Error: " + error.message);
    } finally {
        generateButton.disabled = false;
        generateButton.textContent = "Generate Voice";
    }
});
