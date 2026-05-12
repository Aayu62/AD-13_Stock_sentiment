async function analyze() {
    const input = document.getElementById("inputText").value;
    const texts = input.split("\n").map(line => line.trim()).filter(line => line !== "");

    if (texts.length === 0) {
        document.getElementById("results").innerHTML = "<p>Please enter at least one line of text.</p>";
        document.getElementById("summary").innerHTML = "";
        return;
    }

    document.getElementById("results").innerHTML = "<p>Analyzing...</p>";
    document.getElementById("summary").innerHTML = "";

    try {
        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ texts: texts })
        });

        if (!response.ok) {
            const errorBody = await response.json().catch(() => null);
            const message = errorBody?.detail || "Unable to analyze sentiment.";
            throw new Error(message);
        }

        const data = await response.json();

        let resultHTML = "";
        data.results.forEach(item => {
            const cls = item.sentiment === "Positive" ? "positive" : "negative";
            resultHTML += `<p><b>${item.text}</b> → <span class="${cls}">${item.sentiment}</span></p>`;
        });

        document.getElementById("results").innerHTML = resultHTML;
        document.getElementById("summary").innerHTML =
            `<b>Positive:</b> ${data.summary.positive_percent}% <br>
             <b>Negative:</b> ${data.summary.negative_percent}%`;
    } catch (error) {
        document.getElementById("results").innerHTML = `<p class="error">Error: ${error.message}</p>`;
        document.getElementById("summary").innerHTML = "";
    }
}
