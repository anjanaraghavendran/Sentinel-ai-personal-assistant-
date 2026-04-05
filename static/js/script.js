document.addEventListener("DOMContentLoaded", () => {
    // 1. Cursor Glow & Parallax Effect
    const cursorGlow = document.getElementById("cursorGlow");
    const container = document.querySelector(".glass-container");
    const particles = document.querySelectorAll(".bg-particle");

    document.addEventListener("mousemove", (e) => {
        const x = e.clientX;
        const y = e.clientY;

        // Move cursor glow
        if (cursorGlow) {
            cursorGlow.style.left = `${x}px`;
            cursorGlow.style.top = `${y}px`;
        }

        // Calculate offset for parallax
        const xOffset = (x / window.innerWidth) - 0.5;
        const yOffset = (y / window.innerHeight) - 0.5;

        // Container subtle tilt/shift
        if (container) {
            container.style.transform = `perspective(1000px) rotateY(${xOffset * 5}deg) rotateX(${-yOffset * 5}deg) translateZ(10px)`;
        }

        // Background particles move slightly in opposite direction
        if (particles.length > 2) {
            particles[0].style.transform = `translate(${xOffset * -40}px, ${yOffset * -40}px)`;
            particles[1].style.transform = `translate(${xOffset * 60}px, ${yOffset * 60}px)`;
            particles[2].style.transform = `translate(${xOffset * -20}px, ${yOffset * 20}px)`;
        }
    });

    // 2. Poll Status from Backend
    const statusText = document.getElementById("statusText");
    const aiOrb = document.getElementById("aiOrb");

    async function pollStatus() {
        try {
            const response = await fetch('/status');
            const data = await response.json();
            const currentStatus = data.status;

            if (statusText && statusText.innerText !== currentStatus) {
                // Update text
                statusText.innerText = currentStatus;
                
                // Update styling based on status
                if (aiOrb) {
                    aiOrb.className = "orb"; // reset classes
                    if (currentStatus === "Listening...") {
                        aiOrb.classList.add("state-listening");
                    } else if (currentStatus === "Activated") {
                        aiOrb.classList.add("state-activated");
                    } else if (currentStatus === "Executing Productive Mode") {
                        aiOrb.classList.add("state-executing");
                    } else if (currentStatus === "Offline") {
                        aiOrb.classList.add("state-offline");
                    } else {
                        aiOrb.classList.add("state-listening"); 
                    }
                }
            }
        } catch (error) {
            console.error("Error fetching status:", error);
        }
    }

    // Poll every 500ms
    setInterval(pollStatus, 500);
});
