alert("JS Connected");

document.getElementById("predictionForm").addEventListener("submit", function(e) {
    e.preventDefault();

    let formData = new FormData(this);

    fetch("/predict", {
        method: "POST",
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById("result").innerHTML =
        "Predicted House Price: ₹ " + data.price;
    });
});