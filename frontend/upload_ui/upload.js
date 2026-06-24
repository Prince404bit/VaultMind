const API  = "http://127.0.0.1:8000";
const AUTH = { "X-API-Key": "local-dev-key-001" };

function showStatus(msg, type) {
    const bar = document.getElementById("statusBar");
    bar.textContent = msg;
    bar.className = `status-bar show ${type}`;
}

async function uploadFile(input) {
    const file = input.files[0];
    if (!file) return;

    showStatus(`Uploading ${file.name}...`, "loading");

    const form = new FormData();
    form.append("file", file);

    try {
        const res  = await fetch(`${API}/documents/upload`, { method: "POST", headers: AUTH, body: form });
        const data = await res.json();
        if (!res.ok) { showStatus(`Error: ${data.detail}`, "error"); return; }
        showStatus(`✓ ${file.name} uploaded and indexed (v${data.version})`, "success");
        input.value = "";
        loadDocuments();
    } catch (e) {
        showStatus(`✗ Upload failed — is the server running?`, "error");
    }
}

async function loadDocuments() {
    try {
        const res  = await fetch(`${API}/documents/`, { headers: AUTH });
        const docs = await res.json();
        const list = document.getElementById("docList");

        if (!docs.length) {
            list.innerHTML = `<div class="empty-state">No documents yet. Upload one above.</div>`;
            return;
        }

        list.innerHTML = docs.map(d => `
            <div class="doc-item">
                <div class="doc-icon">📄</div>
                <div class="doc-info">
                    <div class="doc-name">${d.filename}</div>
                    <div class="doc-meta">${d.pages} pages · v${d.version} · ${new Date(d.created_at).toLocaleDateString()}</div>
                </div>
                <button class="del-btn" onclick="deleteDoc('${d.id}')" title="Delete">✕</button>
            </div>
        `).join("");
    } catch (e) {
        document.getElementById("docList").innerHTML = `<div class="empty-state">Could not load documents.</div>`;
    }
}

async function deleteDoc(id) {
    if (!confirm("Delete this document?")) return;
    await fetch(`${API}/documents/${id}`, { method: "DELETE", headers: AUTH });
    loadDocuments();
}

loadDocuments();
