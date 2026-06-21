const API = "http://localhost:5000/api/users/reset-password";

document
    .getElementById("resetForm")
    .addEventListener("submit", resetPassword);

async function resetPassword(e) {
    e.preventDefault();

    const email = document.getElementById("email").value.trim();
    const password = document.getElementById("password").value;
    const confirmPassword = document.getElementById("confirmPassword").value;

    if (password !== confirmPassword) {
        alert("Passwords do not match");
        return;
    }

    try {
        const res = await fetch(API, {
            method: "PUT",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                email: email,
                password: password
            })
        });

        const data = await res.json();

        if (res.ok) {
            alert("Password updated successfully");
            window.location.href = "login.html";
        } else {
            alert(data.error);
        }

    } catch (error) {
        console.log(error);
        alert("Server error");
    }
}