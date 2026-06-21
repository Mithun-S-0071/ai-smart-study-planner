const API_BASE = "http://localhost:5000/api/tasks";

// Logged in user
const loggedUser = JSON.parse(
    localStorage.getItem("loggedInUser")
);

if (!loggedUser) {
    alert("Please login first");
    window.location.href = "login.html";
}

const USER_ID = loggedUser.email;


// ---------------- PAGE LOAD ----------------
document.addEventListener("DOMContentLoaded", function () {
    autofillSubjectAndTopic();
    loadTasks();
});


// ---------------- AUTO FILL ----------------
function autofillSubjectAndTopic() {
    const savedSubject =
        localStorage.getItem("plannerSubject");

    const savedTopic =
        localStorage.getItem("plannerTopic");

    if (savedSubject) {
        document.getElementById("subject").value =
            savedSubject;
    }

    if (savedTopic) {
        document.getElementById("task").value =
            savedTopic;
    }
}


// ---------------- ADD TASK ----------------
async function addTask() {
    const subject =
        document.getElementById("subject").value.trim();

    const task =
        document.getElementById("task").value.trim();

    const date =
        document.getElementById("date").value;

    const priority =
        document.getElementById("priority").value;

    if (!subject || !task || !date || !priority) {
        alert("Please fill all fields.");
        return;
    }

    const taskData = {
        user_id: USER_ID,
        subject: subject,
        title: task,
        due_date: date,
        priority: priority,
        status: "pending"
    };

    try {
        const response = await fetch(
            `${API_BASE}/add`,
            {
                method: "POST",
                headers: {
                    "Content-Type":
                        "application/json"
                },
                body: JSON.stringify(taskData)
            }
        );

        const result = await response.json();

        if (result.error) {
            alert(result.error);
            return;
        }

        alert(
            "Study plan added successfully"
        );

        clearForm();
        loadTasks();

    } catch (error) {
        console.error(
            "Error adding task:",
            error
        );
    }
}


// ---------------- LOAD TASKS ----------------
async function loadTasks() {
    const taskList =
        document.getElementById("taskList");

    taskList.innerHTML = "";

    try {
        const response = await fetch(
            `${API_BASE}/user/${USER_ID}`
        );

        const result = await response.json();
        const tasks = result.data || [];

        if (tasks.length === 0) {
            taskList.innerHTML = `
                <li class="empty-message">
                    No study plans added yet.
                </li>
            `;

            updateSummary([]);
            return;
        }

        tasks.forEach(task => {
            const li =
                document.createElement("li");

            if (task.priority === "High") {
                li.classList.add(
                    "priority-high"
                );
            }

            if (task.priority === "Medium") {
                li.classList.add(
                    "priority-medium"
                );
            }

            if (task.priority === "Low") {
                li.classList.add(
                    "priority-low"
                );
            }

            if (
                task.status === "completed"
            ) {
                li.classList.add(
                    "completed-task"
                );
            }

            li.innerHTML = `
                <div class="task-content">
                    <strong>Subject:</strong> ${task.subject}<br>
                    <strong>Topic:</strong> ${task.title}<br>
                    <strong>Study Date:</strong> ${task.due_date}<br>
                    <strong>Importance:</strong> ${task.priority}<br>
                    <strong>Status:</strong> ${task.status}
                </div>

                <div class="task-buttons">

                    ${
                        task.status === "pending"
                        ? `
                        <button
                            class="test-btn"
                            onclick="startMockTest(
                                '${task.id}',
                                '${task.subject}',
                                '${task.title}'
                            )"
                        >
                            Take Mock Test
                        </button>
                        `
                        : `
                        <button
                            class="complete-btn"
                            disabled
                        >
                            Test Completed
                        </button>
                        `
                    }

                    <button
                        class="delete-btn"
                        onclick="deleteTask('${task.id}')"
                    >
                        Delete
                    </button>

                </div>
            `;

            taskList.appendChild(li);
        });

        updateSummary(tasks);

    } catch (error) {
        console.error(
            "Error loading tasks:",
            error
        );
    }
}


// ---------------- START MOCK TEST ----------------
function startMockTest(
    taskId,
    subject,
    topic
) {
    localStorage.setItem(
        "mockTaskId",
        taskId
    );

    localStorage.setItem(
        "mockSubject",
        subject
    );

    localStorage.setItem(
        "mockTopic",
        topic
    );

    window.location.href =
        "mocktest.html";
}


// ---------------- DELETE TASK ----------------
async function deleteTask(id) {
    try {
        await fetch(
            `${API_BASE}/delete/${id}`,
            {
                method: "DELETE"
            }
        );

        loadTasks();

    } catch (error) {
        console.error(
            "Error deleting task:",
            error
        );
    }
}


// ---------------- SUMMARY ----------------
function updateSummary(tasks) {
    const total =
        tasks.length;

    const completed =
        tasks.filter(
            task =>
                task.status ===
                "completed"
        ).length;

    const pending =
        total - completed;

    document.getElementById(
        "totalTasks"
    ).textContent = total;

    document.getElementById(
        "completedTasks"
    ).textContent =
        completed;

    document.getElementById(
        "pendingTasks"
    ).textContent =
        pending;
}


// ---------------- CLEAR FORM ----------------
function clearForm() {
    document.getElementById(
        "date"
    ).value = "";

    document.getElementById(
        "priority"
    ).value = "";
}