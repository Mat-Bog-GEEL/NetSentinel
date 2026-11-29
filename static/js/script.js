
const currentPath = window.location.pathname;

document.querySelectorAll(".navigation a").forEach(link => {

    if (link.getAttribute("href") === currentPath) {
        link.classList.add("active");
    }

});
