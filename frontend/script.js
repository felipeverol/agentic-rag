const API_URL = "http://localhost:8000";

const messagesDiv = document.getElementById("messages");
const userInput = document.getElementById("userInput");
const uploadStatus = document.getElementById("uploadStatus");

function addMessage(text, classes, id = null) {
  const div = document.createElement("div");
  div.classList.add("message");

  if (Array.isArray(classes)) {
    div.classList.add(...classes);
  } else {
    div.classList.add(classes);
  }

  div.innerText = text;
  if (id) div.id = id;

  messagesDiv.appendChild(div);
  messagesDiv.scrollTop = messagesDiv.scrollHeight;
  return div;
}


/* CHAT */
async function sendMessage() {
  const query = userInput.value.trim();
  if (!query) return;

  addMessage(query, "user");
  userInput.value = "";

  const thinking = addMessage("🤖 Agente está pensando...", ["bot", "thinking"], "thinking");

  try {
    const response = await fetch(
      `${API_URL}/chat?query=${encodeURIComponent(query)}`
    );

    const data = await response.json();
    thinking.remove();

    addMessage(data.response, "bot");

  } catch (err) {
    thinking.remove();
    addMessage("❌ Erro ao falar com o servidor.", "bot");
  }
}

/* UPLOAD */
async function uploadFile() {
  const fileInput = document.getElementById("fileInput");
  if (!fileInput.files.length) {
    uploadStatus.innerText = "Selecione um PDF.";
    return;
  }

  const formData = new FormData();
  formData.append("file", fileInput.files[0]);

  uploadStatus.innerText = "Enviando PDF...";

  try {
    const response = await fetch(`${API_URL}/upload`, {
      method: "POST",
      body: formData
    });

    if (!response.ok) throw new Error();

    uploadStatus.innerText = "✅ PDF indexado com sucesso!";
    addMessage("📄 Material carregado. Pode perguntar!", "bot");

  } catch {
    uploadStatus.innerText = "❌ Erro ao enviar o PDF.";
  }
}

/* Enter */
userInput.addEventListener("keydown", (e) => {
  if (e.key === "Enter") sendMessage();
});
