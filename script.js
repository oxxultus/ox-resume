const themeToggle = document.getElementById("theme-toggle");
function setTheme(theme) {
    const dark = theme === "dark";
    document.body.classList.toggle("dark-theme", dark);
    themeToggle.setAttribute("aria-label", dark ? "라이트 모드로 전환" : "다크 모드로 전환");
    themeToggle.firstElementChild.className = dark ? "fas fa-sun" : "fas fa-moon";
}
setTheme(localStorage.getItem("theme") || (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light"));
themeToggle.addEventListener("click", () => {
    const next = document.body.classList.contains("dark-theme") ? "light" : "dark";
    localStorage.setItem("theme", next);
    setTheme(next);
});
window.addEventListener("storage", event => {
    if (event.key === "theme" && event.newValue) setTheme(event.newValue);
});


function initProjectDialog() {
    const dialog = document.getElementById("project-dialog");
    const frame = document.getElementById("project-dialog-frame");
    const title = document.getElementById("project-dialog-title");
    const externalLink = document.getElementById("project-dialog-external");
    if (!dialog || !frame || !title || !externalLink) return;

    document.addEventListener("click", event => {
        const trigger = event.target.closest(".project-detail-trigger");
        if (!trigger || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
        event.preventDefault();
        const projectId = trigger.dataset.projectId;
        const detailUrl = `project.html?id=${encodeURIComponent(projectId)}`;
        title.textContent = trigger.dataset.projectTitle || "프로젝트 상세";
        externalLink.href = detailUrl;
        frame.src = `${detailUrl}&embed=1`;
        frame.title = `${title.textContent} 프로젝트 상세`;
        dialog.showModal();
    });

    const close = () => dialog.close();
    dialog.querySelector(".project-dialog-close")?.addEventListener("click", close);
    dialog.addEventListener("click", event => { if (event.target === dialog) close(); });
    dialog.addEventListener("close", () => frame.removeAttribute("src"));
}

function initEvidenceDialog() {
    const dialog = document.getElementById("evidence-dialog");
    const image = document.getElementById("evidence-dialog-image");
    const title = document.getElementById("evidence-dialog-title");
    if (!dialog || !image || !title) return;
    document.addEventListener("click", event => {
        const trigger = event.target.closest(".evidence-trigger");
        if (!trigger) return;
        title.textContent = trigger.dataset.evidenceTitle || "증빙자료";
        image.src = trigger.dataset.evidenceSrc;
        image.alt = `${title.textContent} 증빙 이미지`;
        dialog.showModal();
    });
    dialog.querySelector(".evidence-dialog-close")?.addEventListener("click", () => dialog.close());
    dialog.addEventListener("click", event => { if (event.target === dialog) dialog.close(); });
    dialog.addEventListener("close", () => { image.removeAttribute("src"); });
}

async function updateGitHubStats() {
    const username = "oxxultus";
    const cacheKey = "github_stats_cache";
    const cacheDuration = 24 * 60 * 60 * 1000; // 24 hours

    const reposNumElement = document.querySelector(".stat-item:nth-child(2) .stat-number");
    const commitsNumElement = document.querySelector(".stat-item:nth-child(3) .stat-number");

    // LocalStorage Caching Helper
    const cachedData = localStorage.getItem(cacheKey);
    const cachedTime = localStorage.getItem(cacheKey + "_time");

    if (cachedData && cachedTime && (Date.now() - cachedTime < cacheDuration)) {
        const stats = JSON.parse(cachedData);
        if (reposNumElement) reposNumElement.textContent = stats.repos + "+";
        if (commitsNumElement) commitsNumElement.textContent = stats.commits.toLocaleString() + "+";
        return;
    }

    try {
        // Fetch public repositories count
        const userResponse = await fetch(`https://api.github.com/users/${username}`);
        if (!userResponse.ok) throw new Error("Failed to fetch user info");
        const userData = await userResponse.json();
        const reposCount = userData.public_repos;

        // Fetch commits count
        const commitsResponse = await fetch(`https://api.github.com/search/commits?q=author:${username}`);
        if (!commitsResponse.ok) throw new Error("Failed to fetch commits info");
        const commitsData = await commitsResponse.json();
        const commitsCount = commitsData.total_count;

        // Update DOM
        if (reposNumElement) reposNumElement.textContent = reposCount + "+";
        if (commitsNumElement) commitsNumElement.textContent = commitsCount.toLocaleString() + "+";

        // Save to cache
        localStorage.setItem(cacheKey, JSON.stringify({ repos: reposCount, commits: commitsCount }));
        localStorage.setItem(cacheKey + "_time", Date.now());
    } catch (error) {
        console.error("Failed to fetch real-time GitHub stats, using defaults:", error);
        if (reposNumElement) reposNumElement.textContent = "9+";
        if (commitsNumElement) commitsNumElement.textContent = "736+";
    }
}

document.addEventListener("DOMContentLoaded", () => {
    initProjectDialog();
    initEvidenceDialog();
    updateGitHubStats();

    // Contact Form Mailto Integration
    const contactForm = document.getElementById("contact-form");
    if (contactForm) {
        contactForm.addEventListener("submit", (e) => {
            e.preventDefault();
            const name = document.getElementById("name").value;
            const email = document.getElementById("email").value;
            const message = document.getElementById("message").value;

            // Construct mailto details
            const subject = encodeURIComponent(`[Yeongjin.Dev] ${name}님으로부터의 포트폴리오 문의`);
            const body = encodeURIComponent(
                `이름 / 회사명: ${name}\n` +
                `보낸사람 이메일: ${email}\n\n` +
                `[문의 내용]\n${message}`
            );

            const mailtoUrl = `mailto:oxxultus@gmail.com?subject=${subject}&body=${body}`;

            // Redirect browser to mailto link
            window.location.href = mailtoUrl;
        });
    }

    const backToTopBtn = document.getElementById("back-to-top");
    if (backToTopBtn) {
        window.addEventListener("scroll", () => {
            if (window.scrollY > 300) {
                backToTopBtn.classList.add("show");
            } else {
                backToTopBtn.classList.remove("show");
            }
        });

        backToTopBtn.addEventListener("click", () => {
            window.scrollTo({
                top: 0,
                behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth"
            });
        });
    }
});
