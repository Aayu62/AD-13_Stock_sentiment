async function analyze() {
    const input = document.getElementById("inputText").value;

    const texts = input.split("\n").filter(line => line.trim() !== "");

    const response = await fetch("https://ad-13-stock-sentiment.onrender.com/predict", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ texts: texts })
    });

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
}