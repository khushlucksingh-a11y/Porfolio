document.addEventListener("DOMContentLoaded", () => {
  const target = document.getElementById("typing-text");
  const text = "My HTML Projects";
  let i = 0;
  let deleting = false;

  function loopTyping() {
    if (!deleting) {
      target.textContent = text.substring(0, i + 1);
      i++;
      if (i === text.length) {
        deleting = true;
        setTimeout(loopTyping, 1200);
        return;
      }
    } else {
      target.textContent = text.substring(0, i - 1);
      i--;
      if (i === 0) {
        deleting = false;
      }
    }
    setTimeout(loopTyping, deleting ? 80 : 120);
  }

  loopTyping();
});
