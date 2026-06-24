const API     = "http://127.0.0.1:8000";
const HEADERS = { "Content-Type": "application/json", "X-API-Key": "local-dev-key-001" };

async function sendQuestion() {
    const input   = document.getElementById("questionInput");
    const sendBtn = document.getElementById("sendBtn");
    const question = input.value.trim();
    if (!question) return;

    document.getElementById("welcome")?.remove();

    addMessage(question, "user");
    input.value = "";
    sendBtn.disabled = true;

    const botWrap = addMessage("", "bot", true);
    const botMsg  = botWrap.querySelector(".message");

    try {
        const res = await fetch(`${API}/stream/query`, {
            method: "POST",
            headers: HEADERS,
            body: JSON.stringify({ question })
        });

        const reader  = res.body.getReader();
        const decoder = new TextDecoder();
        let full = "";

        while (true) {
            const { done, value } = await reader.read();
            if (done) break;
            const lines = decoder.decode(value).split("\n");
            for (const line of lines) {
                if (!line.startsWith("data: ")) continue;
                const token = line.slice(6);
                if (token === "[DONE]") break;
                full += token;
                botMsg.classList.remove("typing");
                botMsg.textContent = full;
                scrollBottom();
            }
        }

        // fetch metadata separately
        const meta = await fetch(`${API}/chat/history`, { headers: HEADERS });
        const history = await meta.json();
        if (history.length > 0) {
            const last = history[0];
            addMeta(botWrap, last.verification_label, last.confidence_score);
        }

    } catch (e) {
        botMsg.classList.remove("typing");
        botMsg.textContent = "⚠ Could not reach the server. Make sure VaultMind backend is running.";
    }

    sendBtn.disabled = false;
    input.focus();
}

function addMessage(text, role, typing = false) {
    const box  = document.getElementById("chatBox");
    const wrap = document.createElement("div");
    wrap.className = `message-wrap ${role}`;

    const label = document.createElement("div");
    label.className = "msg-label";
    label.textContent = role === "user" ? "You" : "VaultMind";

    const msg = document.createElement("div");
    msg.className = `message ${role}${typing ? " typing" : ""}`;
    msg.textContent = text;

    wrap.appendChild(label);
    wrap.appendChild(msg);
    box.appendChild(wrap);
    scrollBottom();
    return wrap;
}

function addMeta(wrap, verification, confidence) {
    const verMap = {
        "Verified":           { cls: "verified",   icon: "✓ Verified" },
        "Partially Verified": { cls: "partial",    icon: "~ Partial"  },
        "Unverified":         { cls: "unverified", icon: "✗ Unverified" }
    };
    const v = verMap[verification] || verMap["Unverified"];

    const meta = document.createElement("div");
    meta.className = "msg-meta";
    meta.innerHTML = `
        <span class="${v.cls}">${v.icon}</span>
        <span>Confidence: ${(confidence * 100).toFixed(0)}%</span>
    `;
    wrap.appendChild(meta);
}

function scrollBottom() {
    const box = document.getElementById("chatBox");
    box.scrollTop = box.scrollHeight;
}

document.getElementById("questionInput").addEventListener("keydown", e => {
    if (e.key === "Enter" && !e.shiftKey) sendQuestion();
});
