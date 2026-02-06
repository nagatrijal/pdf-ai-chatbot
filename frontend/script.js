async function uploadPDF() {
  const fileInput = document.getElementById("pdf");
  const status = document.getElementById("status");

  if (!fileInput.files.length) {
    status.innerHTML = "❌ Please select a PDF first";
    status.style.color = "red";
    return;
  }

  const formData = new FormData();
  formData.append("file", fileInput.files[0]);

  status.innerHTML = "⏳ Uploading and training PDF...";
  status.style.color = "green";

  try {
    const response = await fetch("http://127.0.0.1:8000/upload-pdf", {
      method: "POST",
      body: formData
    });

    // 🔴 IMPORTANT CHECK
    if (!response.ok) {
      const text = await response.text();
      throw new Error(text);
    }

    const data = await response.json();
    status.innerHTML = "✅ " + data.message;
    status.style.color = "green";

  } catch (error) {
    console.error("UPLOAD ERROR:", error);
    status.innerHTML = "❌ Error while uploading PDF";
    status.style.color = "red";
  }
}



async function ask() {
  const questionInput = document.getElementById("question");
  const answerBox = document.getElementById("answerBox");
  const question = questionInput.value.trim();

  if (!question) return;

  answerBox.innerText = "⏳ Thinking...";

  try {
    const res = await fetch(
      `http://127.0.0.1:8000/ask?query=${encodeURIComponent(question)}`,
      { method: "POST" }
    );

    if (!res.ok) {
      const text = await res.text();
      throw new Error(text);
    }

    const data = await res.json();
    answerBox.innerText = data.answer;

  } catch (error) {
    console.error("ASK ERROR:", error);
    answerBox.innerText = "❌ Error while answering";
  }
}

