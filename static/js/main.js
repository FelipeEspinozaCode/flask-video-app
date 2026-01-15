document.addEventListener("DOMContentLoaded", () => {

    /* =====================
       DARK MODE
    ====================== */
    const btn = document.getElementById("darkToggle");
    if (btn) {
        btn.onclick = () => {
            document.body.classList.toggle("dark");
            localStorage.setItem("dark", document.body.classList.contains("dark"));
        };
    }

    if (localStorage.getItem("dark") === "true") {
        document.body.classList.add("dark");
    }

    /* =====================
       EDITAR NOMBRE (UX)
    ====================== */
    const editIcon = document.getElementById("edit-name");
    const text = document.getElementById("username-text");
    const input = document.getElementById("username-input");

    if (editIcon && text && input) {
        editIcon.onclick = () => {
            text.hidden = true;
            input.hidden = false;
            input.focus();
        };

        input.onblur = () => {
            text.textContent = input.value || text.textContent;
            input.hidden = true;
            text.hidden = false;
        };
    }

    /* =====================
       VIDEO PREVIEW HOVER
    ====================== */
    document.querySelectorAll(".video-card video").forEach(video => {
        video.addEventListener("mouseenter", () => video.play());
        video.addEventListener("mouseleave", () => {
            video.pause();
            video.currentTime = 0;
        });
    });

    /* =====================
       LOGIN – MOSTRAR / OCULTAR PASSWORD
    ====================== */
    const toggle = document.querySelector(".toggle-password");
    const password = document.getElementById("password");

    if (toggle && password) {
        toggle.addEventListener("click", () => {
            const visible = password.type === "text";
            password.type = visible ? "password" : "text";
            toggle.classList.toggle("bi-eye");
            toggle.classList.toggle("bi-eye-slash");
        });
    }

});
