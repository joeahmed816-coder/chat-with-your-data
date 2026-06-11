const API = "http://localhost:8000";

// ── Drag & Drop ──
const dropZone = document.getElementById("dropZone");
const fileInput = document.getElementById("fileInput");

dropZone.addEventListener("dragover", (e) => {
    e.preventDefault();
    dropZone.classList.add("dragover");
});

dropZone.addEventListener("dragleave", () => {
    dropZone.classList.remove("dragover");
});

dropZone.addEventListener("drop", (e) => {
    e.preventDefault();
    dropZone.classList.remove("dragover");
    fileInput.files = e.dataTransfer.files;
    renderFileList();
});

fileInput.addEventListener("change", renderFileList);

function renderFileList() {
    const list = document.getElementById("fileList");
    list.innerHTML = "";
    for (const file of fileInput.files) {
        const chip = document.createElement("div");
        chip.className = "file-chip";
        chip.innerHTML = `
            <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>
                <polyline points="14 2 14 8 20 8"/>
            </svg>
            <span>${file.name}</span>
        `;
        list.appendChild(chip);
    }
}

// ── Upload ──
async function uploadFile() {
    const files = fileInput.files;
    if (files.length === 0) {
        showToast("اختار ملف الأول", "error");
        return;
    }

    const btn = document.getElementById("uploadBtn");
    btn.disabled = true;
    btn.textContent = "Uploading...";
    setStatus("loading", "Uploading...");

    const formData = new FormData();
    for (const file of files) {
        formData.append("files", file);
    }

    try {
        const res = await fetch(`${API}/upload`, {
            method: "POST",
            body: formData
        });

        const data = await res.json();

        // Add to uploaded list
        const uploadedList = document.getElementById("uploadedFiles");
        const empty = uploadedList.querySelector(".empty-state");
        if (empty) empty.remove();

        for (const file of files) {
            const item = document.createElement("div");
            item.className = "uploaded-item";
            item.innerHTML = `
                <div class="dot"></div>
                <span>${file.name}</span>
            `;
            uploadedList.appendChild(item);
        }

        document.getElementById("fileList").innerHTML = "";
        showToast(data.message, "success");
        setStatus("ready", "Ready");

    } catch (err) {
        showToast("Upload failed", "error");
        setStatus("error", "Error");
    }

    btn.disabled = false;
    btn.innerHTML = `
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <polyline points="17 8 12 3 7 8"/>
            <line x1="12" y1="3" x2="12" y2="15"/>
            <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/>
        </svg>
        Upload Files
    `;
}

// ── Chat ──
async function askQuestion() {
    const input = document.getElementById("question");
    const question = input.value.trim();
    if (!question) return;

    const messages = document.getElementById("messages");

    // Remove welcome card
    const welcome = messages.querySelector(".welcome-card");
    if (welcome) welcome.remove();

    // User bubble
    appendMessage("user", question);
    input.value = "";
    input.style.height = "auto";

    // Assistant bubble (streaming)
    const assistantId = "msg-" + Date.now();
    const bubble = appendMessage("assistant", "", assistantId);

    const sendBtn = document.getElementById("sendBtn");
    sendBtn.disabled = true;
    setStatus("loading", "Thinking...");

    try {
        const response = await fetch(`${API}/chat`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ question })
        });

        const reader = response.body.getReader();
        const decoder = new TextDecoder();
        let fullText = "";

        // Add cursor
        const cursor = document.createElement("span");
        cursor.className = "cursor";
        bubble.appendChild(cursor);

        while (true) {
            const { done, value } = await reader.read();
            if (done) break;
            const chunk = decoder.decode(value);
            fullText += chunk;
            bubble.childNodes[0].textContent = fullText;
            messages.scrollTop = messages.scrollHeight;
        }

        // Remove cursor
        cursor.remove();

        // Extract citations if any
        const citationMatch = fullText.match(/sources[:\s]*([\s\S]+)$/i);
        if (citationMatch) {
            const citDiv = document.createElement("div");
            citDiv.className = "citations";
            citDiv.innerHTML = `<strong>Sources</strong>${citationMatch[1].trim()}`;
            bubble.parentElement.appendChild(citDiv);
        }

        setStatus("ready", "Ready");

    } catch (err) {
        bubble.textContent = "Something went wrong. Try again.";
        setStatus("error", "Error");
    }

    sendBtn.disabled = false;
}

function appendMessage(role, text, id) {
    const messages = document.getElementById("messages");

    const msg = document.createElement("div");
    msg.className = `msg ${role}`;
    if (id) msg.id = id;

    const roleLabel = document.createElement("div");
    roleLabel.className = "msg-role";
    roleLabel.textContent = role === "user" ? "You" : "DataChat";

    const bubble = document.createElement("div");
    bubble.className = "msg-bubble";
    bubble.textContent = text;

    msg.appendChild(roleLabel);
    msg.appendChild(bubble);
    messages.appendChild(msg);
    messages.scrollTop = messages.scrollHeight;

    return bubble;
}

// ── Helpers ──
function handleKey(e) {
    if (e.key === "Enter" && !e.shiftKey) {
        e.preventDefault();
        askQuestion();
    }
}

function autoResize(el) {
    el.style.height = "auto";
    el.style.height = el.scrollHeight + "px";
}

function setStatus(state, text) {
    const dot = document.getElementById("statusDot");
    const label = document.getElementById("statusText");
    dot.className = "status-dot " + (state === "ready" ? "" : state);
    label.textContent = text;
}

function showToast(message, type = "success") {
    const existing = document.querySelector(".toast");
    if (existing) existing.remove();

    const toast = document.createElement("div");
    toast.className = `toast ${type}`;
    toast.textContent = message;
    document.body.appendChild(toast);

    setTimeout(() => toast.remove(), 3000);
}