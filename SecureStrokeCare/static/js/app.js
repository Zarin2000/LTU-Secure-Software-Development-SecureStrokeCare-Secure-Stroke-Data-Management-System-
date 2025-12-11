function confirmAction(message) {
    return confirm(message);
}

document.addEventListener("DOMContentLoaded", function () {
    // Fade-in effect
    const container = document.querySelector(".container");
    if (container) {
        container.style.opacity = 0;
        container.style.transition = "opacity 0.4s ease-in-out";
        setTimeout(() => {
            container.style.opacity = 1;
        }, 30);
    }

    // Show Bootstrap toasts for flash messages
    const toastElList = [].slice.call(
        document.querySelectorAll(".toast")
    );
    toastElList.forEach(function (toastEl) {
        const toast = new bootstrap.Toast(toastEl, { delay: 4000 });
        toast.show();
    });
});
