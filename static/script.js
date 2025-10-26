document.getElementById("solveBtn").addEventListener("click", async () => {
    const prompt = document.getElementById("userPrompt").value;
    const aiAnswerElem = document.getElementById("aiAnswer");
    aiAnswerElem.textContent = "Thinking...";

    try {
        const response = await fetch("/solve", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ prompt })
        });

        const data = await response.json();
        if (data.answer) {
            aiAnswerElem.textContent = data.answer;
        } else {
            aiAnswerElem.textContent = data.error || "Something went wrong!";
        }
    } catch (err) {
        aiAnswerElem.textContent = err.message;
    }
});
