const API  = "http://127.0.0.1:8000";
const AUTH = { "X-API-Key": "local-dev-key-001" };

async function loadSources() {
    const list = document.getElementById("sourcesList");
    try {
        const res  = await fetch(`${API}/documents/`, { headers: AUTH });
        const docs = await res.json();

        if (!docs.length) {
            list.innerHTML = `<div class="empty-state">No documents uploaded yet.</div>`;
            return;
        }

        const cards = await Promise.all(docs.map(async doc => {
            const r    = await fetch(`${API}/sources/${doc.id}`, { headers: AUTH });
            const data = await r.json();
            const chunks = data.chunks.slice(0, 4).map(c => `
                <div class="chunk-item">
                    <div class="chunk-page">Page ${c.page_number}</div>
                    ${c.text}...
                </div>
            `).join("");
            return `
                <div class="source-card">
                    <div class="source-card-header">
                        <div class="source-card-icon">📄</div>
                        <div>
                            <div class="source-card-name">${data.filename}</div>
                            <div class="source-card-pages">${data.pages} pages · ${data.chunks.length} chunks indexed</div>
                        </div>
                    </div>
                    ${chunks}
                </div>
            `;
        }));
        list.innerHTML = cards.join("");
    } catch (e) {
        list.innerHTML = `<div class="empty-state">Could not load sources.</div>`;
    }
}

loadSources();
