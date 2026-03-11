let machines = [];
let selectedMachine = null;

async function fetchMachines() {
  const response = await fetch("/api/machines");
  machines = await response.json();
}

function updateClock() {
  const now = new Date();
  document.getElementById("current-date").textContent = now.toLocaleDateString();
  document.getElementById("current-time").textContent = now.toLocaleTimeString("en-GB");
}

function createMachineCard(machine) {
  return `
    <div class="machine-card" data-id="${machine.id}">
      <div class="machine-card-header">
        <h3 class="machine-card-title">${machine.name}</h3>
        <div class="machine-card-status">
          <div class="status-dot ${machine.status.toLowerCase().replace(" ", "-")}"></div>
          <span class="status-text ${machine.status.toLowerCase().replace(" ", "-")}">${machine.status}</span>
        </div>
      </div>
      <div class="machine-card-body">
        <div class="machine-info-row">
          <span class="machine-info-label">Product:</span>
          <span class="machine-info-value">${machine.product}</span>
        </div>
        <div class="machine-info-row">
          <span class="machine-info-label">Customer:</span>
          <span class="machine-info-value">${machine.customer}</span>
        </div>
      </div>
    </div>
  `;
}

function renderForgingRows() {
  const container = document.getElementById("forging-rows");
  let html = "";

  for (let rowNum = 1; rowNum <= 6; rowNum++) {
    const row = machines.filter(
      (m) => m.departmentId === "dept-forging" && m.rowNumber === rowNum
    );
    const ibh = row.find((m) => m.subType === "IBH");
    const press = row.find((m) => m.subType === "Press");
    const trimming = row.find((m) => m.subType === "Trimming");

    html += `<div class="forging-row">`;
    html += `<div class="forging-card-slot slot-ibh">${
      ibh ? createMachineCard(ibh) : ""
    }</div>`;
    html += `<div class="forging-card-slot slot-line desktop-line"><div class="line-number-desktop">${rowNum}</div></div>`;
    html += `<div class="mobile-line"><div class="line-number-mobile">LINE ${rowNum}</div></div>`;
    html += `<div class="forging-card-slot slot-press">${
      press ? createMachineCard(press) : ""
    }</div>`;
    html += `<div class="forging-card-slot slot-trimming">${
      trimming ? createMachineCard(trimming) : ""
    }</div>`;
    html += `</div>`;
  }

  container.innerHTML = html;

  container.querySelectorAll(".machine-card").forEach((card) => {
    card.addEventListener("click", () => {
      const machine = machines.find((m) => m.id === card.dataset.id);
      openDialog(machine);
    });
  });
}

function renderRawShop() {
  const container = document.getElementById("raw-grid");
  const rawMachines = machines.filter((m) => m.departmentId === "dept-raw");
  container.innerHTML = rawMachines.map((m) => createMachineCard(m)).join("");

  container.querySelectorAll(".machine-card").forEach((card) => {
    card.addEventListener("click", () => {
      const machine = machines.find((m) => m.id === card.dataset.id);
      openDialog(machine);
    });
  });
}

function renderHTSection() {
  const container = document.getElementById("ht-grid");
  const htMachines = machines.filter(
    (m) => m.departmentId === "dept-ht" && m.subType === "HT"
  );
  container.innerHTML = htMachines.map((m) => createMachineCard(m)).join("");

  container.querySelectorAll(".machine-card").forEach((card) => {
    card.addEventListener("click", () => {
      const machine = machines.find((m) => m.id === card.dataset.id);
      openDialog(machine);
    });
  });
}

function renderSBSection() {
  const container = document.getElementById("sb-grid");
  const sbMachines = machines.filter(
    (m) => m.departmentId === "dept-ht" && m.subType === "SB"
  );
  container.innerHTML = sbMachines.map((m) => createMachineCard(m)).join("");

  container.querySelectorAll(".machine-card").forEach((card) => {
    card.addEventListener("click", () => {
      const machine = machines.find((m) => m.id === card.dataset.id);
      openDialog(machine);
    });
  });
}

function renderMPISection() {
  const container = document.getElementById("mpi-grid");
  const mpiMachines = machines.filter(
    (m) => m.departmentId === "dept-ht" && m.subType === "MPI"
  );
  container.innerHTML = mpiMachines.map((m) => createMachineCard(m)).join("");

  container.querySelectorAll(".machine-card").forEach((card) => {
    card.addEventListener("click", () => {
      const machine = machines.find((m) => m.id === card.dataset.id);
      openDialog(machine);
    });
  });
}

function openDialog(machine) {
  selectedMachine = machine;
  document.getElementById("dialog-machine-name").textContent = machine.name;
  document.getElementById("status-select").value = machine.status;
  document.getElementById("product-input").value = machine.product;
  document.getElementById("customer-input").value = machine.customer;
  document.getElementById("dialog-overlay").classList.add("active");
}

function closeDialog() {
  document.getElementById("dialog-overlay").classList.remove("active");
  selectedMachine = null;
}

async function saveDialog() {
  if (!selectedMachine) return;

  const status = document.getElementById("status-select").value;
  const product = document.getElementById("product-input").value;
  const customer = document.getElementById("customer-input").value;

  await fetch(`/api/machines/${selectedMachine.id}`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ status, product, customer }),
  });

  await fetchMachines();
  renderForgingRows();
  renderRawShop();
  renderHTSection();
  renderSBSection();
  renderMPISection();

  closeDialog();
}

async function init() {
  updateClock();
  setInterval(updateClock, 1000);

  await fetchMachines();
  renderForgingRows();
  renderRawShop();
  renderHTSection();
  renderSBSection();
  renderMPISection();

  document.getElementById("dialog-overlay").addEventListener("click", (e) => {
    if (e.target.id === "dialog-overlay") closeDialog();
  });
  document.getElementById("btn-cancel").addEventListener("click", closeDialog);
  document.getElementById("btn-save").addEventListener("click", saveDialog);
}

document.addEventListener("DOMContentLoaded", init);
