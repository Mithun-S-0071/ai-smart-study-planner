const SUBJECT_API = "http://127.0.0.1:5000/api/subjects/";
const TASK_API = "http://127.0.0.1:5000/api/tasks";

// Logged in user check
const loggedUser = JSON.parse(localStorage.getItem("loggedInUser"));

if (!loggedUser) {
    alert("Please login first");
    window.location.href = "login.html";
}

const USER_ID = loggedUser.email;


// ---------------- LOAD SUBJECTS ----------------
async function loadSubjects() {
    try {
        const res = await fetch(SUBJECT_API);
        const subjects = await res.json();

        const container = document.getElementById("subjectsContainer");
        const noSubjectsMessage = document.getElementById("noSubjectsMessage");

        container.innerHTML = "";

        if (!subjects || subjects.length === 0) {
            noSubjectsMessage.style.display = "block";

            document.getElementById("subjectCount").innerText = 0;
            document.getElementById("materialCount").innerText = 0;
            return;
        }

        noSubjectsMessage.style.display = "none";

        let totalMaterials = 0;

        subjects.forEach(subject => {
            let topicCount = 0;

            subject.units.forEach(unit => {
                topicCount += unit.topics.length;
            });

            totalMaterials += topicCount;

            const card = document.createElement("div");
            card.classList.add("subject-card");

            card.innerHTML = `
                <h3>${subject.subjectName}</h3>
                <p>${subject.units.length} Units Available</p>

                <button 
                    class="view-btn"
                    onclick="viewSubject('${subject.id}')">
                    View Syllabus
                </button>
            `;

            container.appendChild(card);
        });

        document.getElementById("subjectCount").innerText =
            subjects.length;

        document.getElementById("materialCount").innerText =
            totalMaterials;

    } catch (error) {
        console.error("Error loading subjects:", error);
    }
}


// ---------------- LOAD TASKS ----------------
async function loadTaskStats() {
    try {
        const response = await fetch(`${TASK_API}/user/${USER_ID}`);
        const result = await response.json();

        console.log("Task API Response:", result);

        const tasks = result.data || result.tasks || [];

        const taskContainer = document.getElementById("taskList");
        const deadlineContainer = document.getElementById("deadlineList");

        if (taskContainer) taskContainer.innerHTML = "";
        if (deadlineContainer) deadlineContainer.innerHTML = "";

        if (tasks.length === 0) {
            if (taskContainer) {
                taskContainer.innerHTML =
                    "<li>No tasks added yet</li>";
            }

            if (deadlineContainer) {
                deadlineContainer.innerHTML =
                    "<li>No deadlines scheduled right now 🎉</li>";
            }
        }

        const completedTasks = tasks.filter(
            task => task.status === "completed"
        ).length;

        const pendingTasks = tasks.filter(
            task => task.status === "pending"
        ).length;

        const completedSubjects = new Set(
            tasks
                .filter(task => task.status === "completed")
                .map(task => task.subject)
        ).size;

        const taskCountEl =
            document.getElementById("taskCount");

        const completedEl =
            document.getElementById("completedTasks");

        const pendingEl =
            document.getElementById("pendingTasks");

        const completedSubjectsEl =
            document.getElementById("completedSubjects");

        if (taskCountEl) taskCountEl.innerText = pendingTasks;
        if (completedEl) completedEl.innerText = completedTasks;
        if (pendingEl) pendingEl.innerText = pendingTasks;
        if (completedSubjectsEl) {
            completedSubjectsEl.innerText = completedSubjects;
        }

        let pendingFound = false;

        tasks.forEach(task => {
            if (task.status === "pending") {
                pendingFound = true;

                if (taskContainer) {
                    const taskItem =
                        document.createElement("li");

                    taskItem.innerHTML =
                        `${task.subject} → ${task.title}`;

                    taskContainer.appendChild(taskItem);
                }

                if (deadlineContainer) {
                    const deadlineItem =
                        document.createElement("li");

                    deadlineItem.innerHTML =
                        `${task.title} → ${task.due_date}`;

                    deadlineContainer.appendChild(deadlineItem);
                }
            }
        });

        if (!pendingFound && tasks.length > 0) {
            if (taskContainer) {
                taskContainer.innerHTML =
                    "<li>All tasks completed 🎉</li>";
            }

            if (deadlineContainer) {
                deadlineContainer.innerHTML =
                    "<li>No upcoming deadlines</li>";
            }
        }

    } catch (error) {
        console.error("Dashboard task error:", error);
    }
}


// ---------------- SUBJECT REDIRECT ----------------
function viewSubject(subjectId) {
    localStorage.setItem(
        "selectedSubject",
        subjectId
    );

    window.location.href = "subject.html";
}


// ---------------- LOGOUT ----------------
function logoutUser() {
    localStorage.removeItem("loggedInUser");
    localStorage.removeItem("isLoggedIn");

    window.location.href = "login.html";
}


// ---------------- LOAD EVERYTHING ----------------
window.onload = function () {
    loadSubjects();
    loadTaskStats();
};