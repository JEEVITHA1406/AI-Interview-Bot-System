const setup = document.getElementById("setup");
const interview = document.getElementById("interview");
const startBtn = document.getElementById("startBtn");
const submitBtn = document.getElementById("submitBtn");
const questionEl = document.getElementById("question");
const answerEl = document.getElementById("answer");
const feedbackEl = document.getElementById("feedback");
const progressText = document.getElementById("progressText");
const progressBar = document.getElementById("progressBar");
let total = 5, current = 1;

startBtn.addEventListener("click", async () => {
  startBtn.disabled = true;
  try {
    const res = await fetch("/start", {method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify({topic:document.getElementById("topic").value})});
    const data = await res.json();
    total = data.total; current = data.number;
    showQuestion(data);
    setup.classList.add("hidden"); interview.classList.remove("hidden");
  } catch(e) { alert("Could not start interview. Please try again."); }
  finally { startBtn.disabled = false; }
});

submitBtn.addEventListener("click", async () => {
  const answer = answerEl.value.trim();
  if (!answer) { alert("Please enter your answer."); return; }
  submitBtn.disabled = true;
  try {
    const res = await fetch("/answer", {method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify({answer})});
    const data = await res.json();
    if (!res.ok) { alert(data.error || "Something went wrong."); return; }
    feedbackEl.innerHTML = `<strong>Practice score: ${data.score}/10</strong><ul>${data.feedback.map(x=>`<li>${escapeHtml(x)}</li>`).join("")}</ul>`;
    feedbackEl.classList.remove("hidden");
    if (data.done) {
      submitBtn.textContent = "View Interview Report";
      submitBtn.disabled = false;
      submitBtn.onclick = () => window.location.href = "/report";
      answerEl.disabled = true;
    } else {
      current = data.number;
      setTimeout(() => { showQuestion(data); feedbackEl.classList.add("hidden"); }, 1300);
    }
  } catch(e) { alert("Could not submit answer. Please try again."); }
  finally { if (submitBtn.textContent !== "View Interview Report") submitBtn.disabled = false; }
});

function showQuestion(data) {
  questionEl.textContent = data.question;
  progressText.textContent = `Question ${data.number} of ${data.total}`;
  progressBar.style.width = `${(data.number / data.total) * 100}%`;
  answerEl.value = ""; answerEl.disabled = false; answerEl.focus();
  submitBtn.textContent = "Submit Answer";
}
function escapeHtml(value) {
  return value.replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
}
