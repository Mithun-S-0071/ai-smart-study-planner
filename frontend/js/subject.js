async function loadSubjectDetails() {
    const subjectId = localStorage.getItem("selectedSubject");

    if (!subjectId) {
        alert("No subject selected");
        window.location.href = "dashboard.html";
        return;
    }

    try {
        const res = await fetch("http://127.0.0.1:5000/api/subjects/");
        const subjects = await res.json();

        const subject = subjects.find(s => s.id === subjectId);

        if (!subject) {
            alert("Subject not found");
            return;
        }

        document.getElementById("subjectTitle").innerText =
            subject.subjectName;

        const unitsContainer =
            document.getElementById("unitsContainer");

        unitsContainer.innerHTML = "";

        // ---------------- UNITS ----------------
        subject.units.forEach(unit => {
            const unitCard = document.createElement("div");
            unitCard.classList.add("unit-card");

            let topicsHTML = "";

            unit.topics.forEach(topic => {
                topicsHTML += `
                    <div class="topic-card">
                        <span>${topic}</span>

                        <button 
                            class="add-task-btn"
                            onclick="selectTopic(
                                '${subject.subjectName}',
                                '${topic}'
                            )">
                            Add Task
                        </button>
                    </div>
                `;
            });

            unitCard.innerHTML = `
                <h2>${unit.unitName}</h2>
                ${topicsHTML}
            `;

            unitsContainer.appendChild(unitCard);
        });

        // ---------------- PRACTICALS ----------------
        const practicalsContainer =
            document.getElementById("practicalsContainer");

        practicalsContainer.innerHTML = "";

        if (subject.practicals) {
            subject.practicals.forEach(practical => {
                const li = document.createElement("li");

                li.innerHTML = `
                    <span>${practical}</span>

                    <button 
                        class="add-task-btn"
                        onclick="selectTopic(
                            '${subject.subjectName}',
                            '${practical}'
                        )">
                        Add Task
                    </button>
                `;

                practicalsContainer.appendChild(li);
            });
        }

    } catch (error) {
        console.log(error);
    }
}


// Redirect to planner
function selectTopic(subjectName, topic) {
    localStorage.setItem("plannerSubject", subjectName);
    localStorage.setItem("plannerTopic", topic);

    window.location.href = "planner.html";
}


loadSubjectDetails();