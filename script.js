
const form = document.getElementById("predictionForm");

const predictBtn = document.getElementById("predictBtn");

const result = document.getElementById("result");

const score = document.getElementById("score");

const error = document.getElementById("error");

const resultMessage = document.getElementById("resultMessage");


// Form Submit Event
form.addEventListener("submit", async function(event) {

    event.preventDefault();

    // Hide previous results
    result.classList.add("hidden");
    error.classList.add("hidden");

    // Button loading
    predictBtn.disabled = true;
    predictBtn.innerText = "Predicting...";

    // Get user input
    const studentData = {

        Age: Number(document.getElementById("Age").value),

        Gender: document.getElementById("Gender").value,

        Country: document.getElementById("Country").value,

        Academic_Level: document.getElementById("Academic_Level").value,

        Most_Used_Platform:
            document.getElementById("Most_Used_Platform").value,

        Purpose_Of_Use:
            document.getElementById("Purpose_Of_Use").value,

        Avg_Daily_Usage_Hours:
            Number(document.getElementById("Avg_Daily_Usage_Hours").value),

        Daily_Unlocks:
            Number(document.getElementById("Daily_Unlocks").value),

        Study_Hours:
            Number(document.getElementById("Study_Hours").value),

        Physical_Activity_Hours:
            Number(document.getElementById("Physical_Activity_Hours").value),

        Sleep_Hours_Per_Night:
            Number(document.getElementById("Sleep_Hours_Per_Night").value),

        Stress_Level:
            document.getElementById("Stress_Level").value

    };


    try {

        // Send data to FastAPI
        const response = await fetch(
            "http://127.0.0.1:8000/predict",
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify(studentData)
            }
        );


        const data = await response.json();


        // Check API response
        if (!response.ok) {

            throw new Error(
                data.detail
                    ? JSON.stringify(data.detail)
                    : "Prediction failed"
            );

        }


        // Show prediction
        score.innerText = data.mental_health_predict;

        resultMessage.innerText =
            "Prediction generated successfully by the Machine Learning model.";

        result.classList.remove("hidden");


    }

    catch (err) {

        error.innerText = "Error: " + err.message;

        error.classList.remove("hidden");

    }

    finally {

        predictBtn.disabled = false;

        predictBtn.innerText = "Predict Mental Health Score";

    }

});
