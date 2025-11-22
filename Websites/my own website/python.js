document.addEventListener("DOMContentLoaded", () => {
  const allDetails = document.querySelectorAll("details");

  allDetails.forEach(detail => {
    detail.addEventListener("toggle", () => {
      if (detail.open) {
        // Smooth scroll into view
        detail.scrollIntoView({ behavior: "smooth", block: "start" });

        // Highlight effect
        detail.style.boxShadow = "0 0 10px #FFD43B";
        setTimeout(() => {
          detail.style.boxShadow = "none";
        }, 800);

        // Animate code blocks inside
        const codes = detail.querySelectorAll("pre");
        codes.forEach(pre => {
          pre.style.opacity = 0;
          pre.style.transition = "opacity 0.6s ease-in-out";
          setTimeout(() => {
            pre.style.opacity = 1;
          }, 100);
        });
      }
    });
  });
});
// Typing effect
    const texts = [
      "Welcome to Python Utilities!",
      "Supercharge your Python skills with practical tools and smart scripts.",
      "A curated hub of Python utilities for learning, building, and exploring.",
      "Simplify coding with ready-to-use Python scripts and utilities.",
      "Explore, learn, and enhance your Python projects with ease.",
      "From automation to data manipulation, find the perfect utility for your needs.",
        "Join a community of Python enthusiasts and share your own utilities.",
        "Unlock the power of Python with our collection of utilities and scripts.",
        "Your go-to resource for Python utilities and tools.",
    ];
    
    let textIndex = 0;
    let charIndex = 0;
    let isDeleting = false;
    const typingSpeed = 100;
    const pauseBetween = 2000;
    
    function typeEffect() {
      const currentText = texts[textIndex];
      
      if (isDeleting) {
        document.getElementById("typing-text").textContent = currentText.substring(0, charIndex - 1);
        charIndex--;
      } else {
        document.getElementById("typing-text").textContent = currentText.substring(0, charIndex + 1);
        charIndex++;
      }
      
      if (!isDeleting && charIndex === currentText.length) {
        setTimeout(() => isDeleting = true, pauseBetween);
      } else if (isDeleting && charIndex === 0) {
        isDeleting = false;
        textIndex = (textIndex + 1) % texts.length;
      }
      
      setTimeout(typeEffect, isDeleting ? typingSpeed / 2 : typingSpeed);
    }
    
    // Start the typing effect after a short delay
    setTimeout(typeEffect, 1000);