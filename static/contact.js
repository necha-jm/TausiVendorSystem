const openBtn = document.getElementById("contact-open");
const modal = document.getElementById("contact-modal");
const closeBtn = document.getElementById("contact-close");
const cancelBtn = document.getElementById("cancelBtn");

openBtn.onclick = e => {
    e.preventDefault();
    modal.style.display = "flex";
};

closeBtn.onclick = () => modal.style.display = "none";
cancelBtn.onclick = () => modal.style.display = "none";

window.onclick = e => {
    if (e.target === modal) modal.style.display = "none";
};
