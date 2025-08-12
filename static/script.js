document.addEventListener('DOMContentLoaded', () => {
    // Text-to-Speech
    const ttsForm = document.getElementById('tts-form');
    ttsForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const text = document.getElementById('tts-text').value;
        const response = await fetch('/tts', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text: text })
        });
        const data = await response.json();
        const resultDiv = document.getElementById('tts-result');
        if (data.file) {
            resultDiv.innerHTML = `<audio controls src="${data.file}"></audio>`;
        } else {
            resultDiv.innerHTML = `<p>Error: ${data.error}</p>`;
        }
    });

    // Text-to-Image
    const ttiForm = document.getElementById('tti-form');
    ttiForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const text = document.getElementById('tti-text').value;
        const response = await fetch('/tti', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text: text })
        });
        const data = await response.json();
        const resultDiv = document.getElementById('tti-result');
        if (data.file) {
            resultDiv.innerHTML = `<img src="${data.file}" alt="Generated Image">`;
        } else {
            resultDiv.innerHTML = `<p>Error: ${data.error}</p>`;
        }
    });

    // Text-to-Voice
    const ttvForm = document.getElementById('ttv-form');
    ttvForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const text = document.getElementById('ttv-text').value;
        const response = await fetch('/ttv', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ text: text })
        });
        const data = await response.json();
        const resultDiv = document.getElementById('ttv-result');
        if (data.file) {
            resultDiv.innerHTML = `<audio controls src="${data.file}"></audio>`;
        } else {
            resultDiv.innerHTML = `<p>Error: ${data.error}</p>`;
        }
    });
});
