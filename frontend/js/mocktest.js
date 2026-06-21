const QUIZ_API = "http://127.0.0.1:5001/generate-quiz";
const TASK_API = "http://127.0.0.1:5000/api/tasks";
const RESULT_API = "http://127.0.0.1:5000/api/progress/save-test";

// Logged user
const loggedUser = JSON.parse(
    localStorage.getItem("loggedInUser")
);

if (!loggedUser) {
    alert("Please login first");
    window.location.href = "login.html";
}

const USER_ID = loggedUser.email;

let quizData = [];


// ---------------- LOAD PAGE ----------------
document.addEventListener("DOMContentLoaded", () => {
    loadTopicInfo();
    generateQuiz();
});


// ---------------- LOAD SUBJECT/TOPIC ----------------
function loadTopicInfo() {
    const subject = localStorage.getItem("mockSubject");
    const topic = localStorage.getItem("mockTopic");

    document.getElementById("subjectName").innerText =
        subject || "Unknown Subject";

    document.getElementById("topicName").innerText =
        topic || "Unknown Topic";
}


// ---------------- GENERATE QUIZ ----------------
async function generateQuiz() {
    const topic = localStorage.getItem("mockTopic");

    try {
        const response = await fetch(QUIZ_API, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                topic: topic
            })
        });

        const data = await response.json();

        quizData = data.questions || [];

        renderQuiz();

    } catch (error) {
        console.error("Quiz generation failed:", error);

        document.getElementById(
            "quizContainer"
        ).innerHTML = `
            <div class="loading-box">
                Failed to generate quiz questions.
            </div>
        `;
    }
}


// ---------------- RENDER QUIZ ----------------
function renderQuiz() {
    const container =
        document.getElementById("quizContainer");

    container.innerHTML = "";

    quizData.forEach((question, index) => {
        const questionCard =
            document.createElement("div");

        questionCard.classList.add("question-card");

        let optionsHTML = "";

        question.options.forEach(option => {
            optionsHTML += `
                <label class="option">
                    <input
                        type="radio"
                        name="q${index}"
                        value="${option}"
                    >
                    ${option}
                </label>
            `;
        });

        questionCard.innerHTML = `
            <h3>
                ${index + 1}. ${question.question}
            </h3>

            ${optionsHTML}
        `;

        container.appendChild(questionCard);
    });
}


// ---------------- SUBMIT TEST ----------------
async function submitTest() {
    let score = 0;

    const reviewContainer =
        document.getElementById("answerReview");

    reviewContainer.innerHTML = "";

    quizData.forEach((question, index) => {
        const selected =
            document.querySelector(
                `input[name="q${index}"]:checked`
            );

        const selectedAnswer =
            selected
                ? selected.value
                : "Not Answered";

        const isCorrect =
            selectedAnswer === question.answer;

        if (isCorrect) {
            score++;
        }

        const reviewCard =
            document.createElement("div");

        reviewCard.classList.add("review-card");

        reviewCard.innerHTML = `
            <h4>Question ${index + 1}</h4>

            <p>
                <strong>Question:</strong>
                ${question.question}
            </p>

            <p>
                <strong>Your Answer:</strong>
                <span style="
                    color: ${
                        isCorrect
                            ? '#22c55e'
                            : '#ef4444'
                    };
                ">
                    ${selectedAnswer}
                </span>
            </p>

            ${
                !isCorrect
                    ? `
                    <p>
                        <strong>Correct Answer:</strong>
                        <span style="color:#22c55e;">
                            ${question.answer}
                        </span>
                    </p>
                    `
                    : `
                    <p style="color:#22c55e;">
                        Correct ✔
                    </p>
                    `
            }

            <hr>
        `;

        reviewContainer.appendChild(
            reviewCard
        );
    });

    const percentage =
        (score / quizData.length) * 100;

    const passed = score >= 6;

    document.getElementById(
        "resultBox"
    ).style.display = "block";

    if (passed) {
        document.getElementById(
            "scoreText"
        ).innerHTML = `
            You scored ${score}/${quizData.length}
            (${percentage.toFixed(0)}%) <br><br>
            <strong>Task Completed Successfully!</strong>
        `;
    } else {
        document.getElementById(
            "scoreText"
        ).innerHTML = `
            You scored ${score}/${quizData.length}
            (${percentage.toFixed(0)}%) <br><br>
            <strong>
                You need minimum 6/10 to complete this task.
            </strong>
        `;
    }

    try {
        // Save test result
        await fetch(RESULT_API, {
            method: "POST",
            headers: {
                "Content-Type":
                    "application/json"
            },
            body: JSON.stringify({
                user_id: USER_ID,
                subject:
                    localStorage.getItem(
                        "mockSubject"
                    ),
                topic:
                    localStorage.getItem(
                        "mockTopic"
                    ),
                score: score,
                total_questions:
                    quizData.length,
                percentage: percentage,
                status:
                    passed
                        ? "passed"
                        : "failed"
            })
        });

        // Complete task only if passed
        if (passed) {
            const taskId =
                localStorage.getItem(
                    "mockTaskId"
                );

            await fetch(
                `${TASK_API}/update/${taskId}`,
                {
                    method: "PUT",
                    headers: {
                        "Content-Type":
                            "application/json"
                    },
                    body: JSON.stringify({
                        status: "completed"
                    })
                }
            );
        }

    } catch (error) {
        console.error(
            "Error saving result:",
            error
        );
    }
}


// ---------------- RETRY TEST ----------------
function retryTest() {
    location.reload();
}


// ---------------- RETURN TO PLANNER ----------------
function goBackPlanner() {
    window.location.href =
        "planner.html";
}

