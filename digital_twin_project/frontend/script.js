async function runSimulation() {
    const condition = document.getElementById("condition").value;
    const dose = document.getElementById("dose").value;
    const clearance = document.getElementById("clearance").value;
    const toxicity = document.getElementById("toxicity").value;

    const url = `http://127.0.0.1:8000/simulate?condition=${condition}&dose_mg=${dose}&intrinsic_clearance=${clearance}&hepatotoxicity_score=${toxicity}`;

    const response = await fetch(url);
    const data = await response.json();

    document.getElementById("result").textContent =
        JSON.stringify(data, null, 2);
}
