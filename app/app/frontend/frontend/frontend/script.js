document.addEventListener("DOMContentLoaded", () => {
    const generateBtn = document.getElementById("generateBtn");
    const voiceText = document.getElementById("voiceText");

    generateBtn.addEventListener("click", () => {
        alert("Voice generation engine is not connected yet.");
    });

    voiceText.addEventListener("input", () => {
        const maxLength = 10000;

        if (voiceText.value.length > maxLength) {
            voiceText.value = voiceText.value.slice(0, maxLength);
        }
    });
});
