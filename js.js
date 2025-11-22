    // Copy code button
    document.querySelectorAll('pre').forEach((pre) => {
      const button = document.createElement('button');
      button.className = 'copy-btn';
      button.textContent = 'Copy';
      pre.appendChild(button);

      button.addEventListener('click', () => {
        const code = pre.querySelector('code');
        navigator.clipboard.writeText(code.innerText).then(() => {
          button.textContent = 'Copied!';
          setTimeout(() => (button.textContent = 'Copy'), 2000);
        });
      });
    });

    // Search filter
    const searchInput = document.getElementById('search');
    if (searchInput) {
      searchInput.addEventListener('input', () => {
        const query = searchInput.value.toLowerCase();
        document.querySelectorAll('.code-snippet').forEach((snippet) => {
          const title = snippet.getAttribute('data-title').toLowerCase();
          snippet.style.display = title.includes(query) ? 'block' : 'none';
        });
      });
  }