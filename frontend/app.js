const API = "http://127.0.0.1:8000";

async function loadQuizzes() {
  const res = await fetch(`${API}/quizzes`);
  const quizzes = await res.json();
  const list = document.getElementById("quizList");
  if (!list) return;
  list.innerHTML = "";
  quizzes.forEach(q => {
    list.innerHTML += `<div class="card"><h3>${q.title}</h3><p>${q.description || ""}</p></div>`;
  });
}