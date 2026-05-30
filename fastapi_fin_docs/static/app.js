let token = "";

// --- AUTHENTICATION ---
async function register() {
    const payload = {
        username: document.getElementById('username').value,
        password: document.getElementById('password').value,
        role: document.getElementById('role').value
    };

    const res = await fetch('/auth/register', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
    });
    
    const data = await res.json();
    if(res.ok) {
        alert("Account created successfully! You can now log in.");
    } else {
        alert("Error: " + data.detail);
    }
}

async function login() {
    const formData = new URLSearchParams();
    formData.append('username', document.getElementById('username').value);
    formData.append('password', document.getElementById('password').value);

    const res = await fetch('/auth/login', {
        method: 'POST',
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
        body: formData
    });
    const data = await res.json();
    if(data.access_token) {
        token = data.access_token;
        document.getElementById('auth-section').style.display = 'none';
        document.getElementById('app-section').style.display = 'block';
    } else {
        alert("Login failed: " + (data.detail || "Incorrect credentials"));
    }
}

// --- DOCUMENT MANAGEMENT ---
async function uploadDocument() {
    const fileInput = document.getElementById('doc-file');
    const statusText = document.getElementById('upload-status');
    
    if (fileInput.files.length === 0) {
        statusText.innerText = "Please select a PDF file first.";
        return;
    }

    const formData = new FormData();
    formData.append("title", document.getElementById('doc-title').value);
    formData.append("company_name", document.getElementById('doc-company').value);
    formData.append("document_type", document.getElementById('doc-type').value);
    formData.append("file", fileInput.files[0]);

    statusText.innerText = "⏳ Uploading and processing AI embeddings... please wait.";

    const res = await fetch('/documents/upload', {
        method: 'POST',
        headers: { 
            'Authorization': 'Bearer ' + token 
        },
        body: formData
    });
    
    if(res.ok) {
        statusText.innerText = "✅ Document successfully uploaded and indexed in Qdrant!";
        fileInput.value = ""; 
    } else {
        const data = await res.json();
        statusText.innerText = "❌ Error: " + (data.detail || "Upload failed. Are you an Admin/Analyst?");
    }
}

async function searchDocs() {
    const query = document.getElementById('search-query').value;
    const resultsDiv = document.getElementById('results');
    
    if(!query) {
        alert("Please enter a search query.");
        return;
    }

    resultsDiv.innerHTML = "<p>Searching AI database...</p>";

    const res = await fetch('/rag/search', {
        method: 'POST',
        headers: { 
            'Content-Type': 'application/json',
            'Authorization': 'Bearer ' + token
        },
        body: JSON.stringify({ query: query, top_k: 5 })
    });
    
    const data = await res.json();
    resultsDiv.innerHTML = "";
    
    if(data.results && data.results.length > 0) {
        data.results.forEach(r => {
            resultsDiv.innerHTML += `
            <div class="result-card" style="background: #ecf0f1; padding: 15px; margin-top: 10px; border-left: 4px solid #3498db;">
                <strong>${r.metadata.company_name} - ${r.metadata.title}</strong>
                <p>${r.content}</p>
                <small style="color: #7f8c8d;">AI Relevance Score: ${r.llm_relevance}/10</small>
            </div>`;
        });
    } else {
        resultsDiv.innerHTML = "<p>No relevant documents found. Make sure you have uploaded something!</p>";
    }
}