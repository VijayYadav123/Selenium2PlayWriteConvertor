const inputArea = document.getElementById('java-code');
const outputArea = document.getElementById('ts-code');
const convertBtn = document.getElementById('convert-btn');
const logsArea = document.getElementById('logs');
const useAiCheckbox = document.getElementById('use-ai');

convertBtn.addEventListener('click', async () => {
    const code = inputArea.value;
    const useAi = useAiCheckbox.checked;
    if (!code.trim()) {
        log("Error: Input is empty.");
        return;
    }

    log("Sending request...", true);
    convertBtn.disabled = true;
    convertBtn.textContent = "⏳";

    try {
        const response = await fetch('http://localhost:8000/convert', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                source_code: code,
                target_language: 'typescript',
                options: {
                    use_llm: useAi
                }
            })
        });

        const data = await response.json();

        if (data.status === 'success') {
            outputArea.value = data.converted_code;
            log("Conversion Successful.");
            data.logs.forEach(l => log(l));
        } else {
            log("Conversion Failed: " + data.status);
            data.logs.forEach(l => log(l));
        }
    } catch (e) {
        log("Network Error: " + e.message);
    } finally {
        convertBtn.disabled = false;
        convertBtn.textContent = "🚀";
    }
});

function log(msg, clear = false) {
    if (clear) logsArea.innerHTML = '';
    const div = document.createElement('div');
    div.textContent = `> ${msg}`;
    logsArea.appendChild(div);
    logsArea.scrollTop = logsArea.scrollHeight;
}
