const API = "http://127.0.0.1:5000/api/users/login";

async function loginUser(event) {
    event.preventDefault();

    const email = document.getElementById("email").value.trim();
    const password = document.getElementById("password").value.trim();

    if (!email || !password) {
        alert("Email and password required");
        return;
    }

    try {
        const res = await fetch(API, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                email: email,
                password: password
            })
        });

        const data = await res.json();

        console.log("Login Response:", data);

        if (!res.ok) {
            alert(data.error || "Login failed");
            return;
        }

        // SAVE LOGGED-IN USER
        localStorage.setItem(
            "loggedInUser",
            JSON.stringify(data.user)
        );

        // Optional login flag
        localStorage.setItem("isLoggedIn", "true");

        alert(data.message || "Login successful 🎉");

        // Redirect to dashboard
        window.location.href = "dashboard.html";

    } catch (error) {
        console.error("Login Error:", error);
        alert("Server connection failed");
    }
}


// AUTO REDIRECT IF ALREADY LOGGED IN
document.addEventListener("DOMContentLoaded", function () {
    const loggedUser = localStorage.getItem("loggedInUser");

    if (loggedUser) {
        console.log("User already logged in");
    }
});