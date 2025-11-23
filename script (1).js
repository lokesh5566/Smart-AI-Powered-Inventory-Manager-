function sendMessage() {
    const input = document.getElementById('chatInput');
    const message = input.value;
    if (!message) return;

    const chatlog = document.getElementById('chatlog');
    chatlog.innerHTML += `<p><b>You:</b> ${message}</p>`;
    input.value = '';

    fetch('/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: message })
    })
    .then(response => response.json())
    .then(data => {
        chatlog.innerHTML += `<p><b>Bot:</b> ${data.response}</p>`;
        chatlog.scrollTop = chatlog.scrollHeight;
    });
}

document.getElementById('addForm').addEventListener('submit', function(e) {
    e.preventDefault();
    const formData = new FormData(this);
    
    fetch('/add', {
        method: 'POST',
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        if (data.status === 'success') {
            location.reload(); // Refresh page to show updated inventory
        }
    });
});