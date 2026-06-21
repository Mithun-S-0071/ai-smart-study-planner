// =============================
// Dynamic Login / Dashboard Button
// =============================
document.addEventListener("DOMContentLoaded", function () {
    const authBtn = document.getElementById("authBtn");

    const user = localStorage.getItem("user");

    if (user) {
        authBtn.textContent = "Dashboard";
        authBtn.href = "dashboard.html";
    } else {
        authBtn.textContent = "Login";
        authBtn.href = "login.html";
    }
});


// =============================
// Popup Feature Card
// =============================
function showCard(title, text, img) {
    document.getElementById("bigCardTitle").innerText = title;
    document.getElementById("bigCardText").innerText = text;
    document.getElementById("bigCardImg").src = img;

    document.getElementById("bigCard").style.display = "block";
    document.getElementById("overlay").style.display = "block";
}


// =============================
// Close Popup
// =============================
function closeCard() {
    document.getElementById("bigCard").style.display = "none";
    document.getElementById("overlay").style.display = "none";
}