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
        resultHTML += `<p><b>${item.text}</b> → ${item.sentiment}</p>`;
    });

    document.getElementById("results").innerHTML = resultHTML;

    document.getElementById("summary").innerHTML =
        `Positive: ${data.summary.positive_percent}% <br>
         Negative: ${data.summary.negative_percent}%`;
}