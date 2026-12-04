console.log("DyeGuard AI Started");

// Dashboard Analysis
function analysePollution() {

    const status = document.getElementById("status");
    const message = document.getElementById("message");

    if (!status||!message) return;

    let risk = 4;

    if (risk >= 3) {
        status.innerText = "High Risk";
        status.style.color = "#dc3545";
        message.innerText =
            "Multiple pollution indicators require attention.";
    }
}

// Manual Water Monitoring
function monitorWater() {

    const phInput = document.getElementById("inputPh");
    const tdsInput = document.getElementById("inputTds");
    const codInput = document.getElementById("inputCod");
    const bodInput = document.getElementById("inputBod");
    const result = document.getElementById("monitorResult");

    if (!phInput||!tdsInput||!codInput||!bodInput||!result) {
        alert("HTML elements not found. Check your input IDs.");
        return;
    }

    if (
        phInput.value === ""||
        tdsInput.value === ""||
        codInput.value === ""||
        bodInput.value === ""
    ) {
        alert("Please enter all four readings.");
        return;
    }

    const ph = Number(phInput.value);
    const tds = Number(tdsInput.value);
    const cod = Number(codInput.value);
    const bod = Number(bodInput.value);

    if (
        !Number.isFinite(ph)||!Number.isFinite(tds)||!Number.isFinite(cod)||!Number.isFinite(bod)||ph < 0||ph > 14||tds < 0||cod < 0||bod < 0
    ) {
        alert("Please enter valid readings.");
        return;
    }

    let risk = 0;
    let recommendations = [];

    if (ph < 6.5||ph > 8.5) {
        risk++;
        recommendations.push("Check pH neutralisation.");
    }

    if (tds > 500) {
        risk++;
        recommendations.push("Investigate dissolved solids.");
    }

    if (cod > 250) {
        risk++;
        recommendations.push("Review chemical treatment.");
    }

    if (bod > 30) {
        risk++;
        recommendations.push("Review biological treatment.");
    }

    let status = "LOW RISK";
    let color = "#198754";

    if (risk >= 3) {
        status = "HIGH RISK";
        color = "#dc3545";
    } else if (risk >= 1) {
        status = "MODERATE RISK";
        color = "#e6a000";
    }

    if (recommendations.length === 0) {
        recommendations.push(
            "No abnormal indicators detected by this demo rule."
        );
    }

    result.innerHTML = `
        <h2>Analysis Results</h2>
        <p>pH: <b>${ph}</b></p>
        <p>TDS: <b>${tds} mg/L</b></p>
        <p>COD: <b>${cod} mg/L</b></p>
        <p>BOD: <b>${bod} mg/L</b></p>

        <hr>

        <h2 style="color:${color}">
            ${status}
        </h2>

        <p>Abnormal indicators: ${risk}/4</p>

        <h3>Recommendations</h3>

        <ul>
            ${recommendations.map(item => ` <li>${item}</li>`).join("")}
        </ul>

        <small>
            Rule-based demonstration result.
            Not a certified AI prediction.
        </small>
    `;
    // Add record to Monitoring History
    const historyBody = document.getElementById("historyBody");

    if (historyBody) {

    // Remove the default empty message
        if (historyBody.innerText.includes("No analysis records yet")) {
            historyBody.innerHTML = "";
        }

        const newRow = historyBody.insertRow(0);

        newRow.insertCell(0).textContent = ph;
        newRow.insertCell(1).textContent = tds;
        newRow.insertCell(2).textContent = cod;
        newRow.insertCell(3).textContent = bod;
        newRow.insertCell(4).textContent = status;
    }
    console.log("Analysis completed:", status);
}
