const API = "http://127.0.0.1:5000/api/users/register";

document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("registerForm");

    form.addEventListener("submit", async function (event) {
        event.preventDefault();

        const username = document.getElementById("username").value.trim();
        const email = document.getElementById("email").value.trim();
        const password = document.getElementById("password").value.trim();

        console.log("Username:", username);
        console.log("Email:", email);
        console.log("Password:", password);
        console.log("Password Length:", password.length);

        if (!username || !email || !password) {
            alert("All fields required");
            return;
        }

        if (password.length < 8) {
            alert("Password must be at least 8 characters");
            return;
        }

        try {
            const res = await fetch(API, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    username: username,
                    email: email,
                    password: password
                })
            });

            const data = await res.json();

            console.log("Backend Response:", data);

            if (!res.ok) {
                alert(data.error || "Registration failed");
                return;
            }

            alert("Account created successfully 🎉");

            window.location.href = "login.html";

        } catch (error) {
            console.error("Registration Error:", error);
            alert("Server connection failed");
        }
    });
});