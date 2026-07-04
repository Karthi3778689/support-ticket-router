const ticketInput = document.getElementById("ticketInput");
const sampleSelect = document.getElementById("sampleSelect");
const routeBtn = document.getElementById("routeBtn");
const loading = document.getElementById("loading");
const results = document.getElementById("results");
const errorBox = document.getElementById("errorBox");

// Load sample tickets into the dropdown on page load
fetch("/samples")
  .then((res) => res.json())
  .then((data) => {
    data.tickets.forEach((ticket, index) => {
      const opt = document.createElement("option");
      opt.value = index;
      opt.textContent = ticket.label;
      sampleSelect.appendChild(opt);
    });
    sampleSelect.dataset.tickets = JSON.stringify(data.tickets);
  });

sampleSelect.addEventListener("change", () => {
  if (sampleSelect.value === "") return;
  const tickets = JSON.parse(sampleSelect.dataset.tickets);
  ticketInput.value = tickets[sampleSelect.value].text;
});

routeBtn.addEventListener("click", async () => {
  errorBox.classList.add("hidden");
  results.classList.add("hidden");
  loading.classList.remove("hidden");

  try {
    const response = await fetch("/route", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ ticket_text: ticketInput.value }),
    });

    const data = await response.json();
    loading.classList.add("hidden");

    if (data.error) {
      showError(data.error);
      return;
    }

    renderResults(data);
  } catch (err) {
    loading.classList.add("hidden");
    showError("Something went wrong: " + err.message);
  }
});

function showError(message) {
  errorBox.textContent = "⚠️ " + message;
  errorBox.classList.remove("hidden");
}

function renderResults(data) {
  const log = data.log.ticket_summary;

  document.getElementById("categoryTag").textContent = "📁 " + log.category;
  document.getElementById("priorityTag").textContent = "⚡ " + log.priority;

  document.getElementById("logDetails").innerHTML = `
    Assigned to: <strong>${log.assigned_team}</strong><br>
    SLA: <strong>${log.sla}</strong><br>
    Logged at: ${log.logged_at}
  `;

  document.getElementById("classifierOutput").textContent =
    `Category: ${data.classifier.category}`;

  document.getElementById("priorityOutput").textContent =
    `Priority: ${data.priority.priority}`;

  document.getElementById("responseOutput").textContent =
    data.response.draft_response;

  results.classList.remove("hidden");
}
