const steps = [
  {
    id: "project",
    title: "Project",
    fields: [
      { key: "projectName", label: "Projectnaam", type: "text", required: true },
      { key: "outcome", label: "Het resultaat in één zin", type: "textarea", required: true },
    ],
  },
  {
    id: "audience",
    title: "Doelgroep",
    fields: [
      {
        key: "audience",
        label: "Voor wie is het?",
        type: "select",
        options: [
          ["internal", "Interne medewerkers"],
          ["customers", "Klanten"],
          ["both", "Beide"],
        ],
        required: true,
      },
    ],
  },
  {
    id: "start",
    title: "Startpunt",
    fields: [
      {
        key: "codebase",
        label: "Startpunt",
        type: "select",
        options: [
          ["new", "Nieuwe codebase"],
          ["existing", "Bestaande repository"],
        ],
        required: true,
      },
      {
        key: "existingRepo",
        label: "Pad of URL van de bestaande repository",
        type: "text",
        showIf: (s) => s.codebase === "existing",
      },
    ],
  },
  {
    id: "board",
    title: "Bord",
    fields: [
      {
        key: "boardTool",
        label: "Waar staat het bord?",
        type: "select",
        options: [
          ["github", "GitHub"],
          ["gitlab", "GitLab"],
          ["taiga", "Taiga"],
        ],
        required: true,
      },
      {
        key: "boardUrl",
        label: "Project- of repository-URL",
        type: "text",
        required: true,
      },
    ],
  },
  {
    id: "infra",
    title: "Infrastructuur",
    fields: [
      {
        key: "infrastructure",
        label: "Infrastructuur in dit project",
        type: "select",
        options: [
          ["greenfield", "Vanaf nul bouwen"],
          ["extend", "Uitbreiden wat er al is"],
          ["out-of-scope", "Buiten scope van dit project"],
        ],
        required: true,
      },
      {
        key: "infrastructureExisting",
        label: "Wat er al staat (cloud, account, cluster, pipelines)",
        type: "textarea",
        showIf: (s) => s.infrastructure === "extend",
      },
    ],
  },
  {
    id: "data",
    title: "Data",
    fields: [
      {
        key: "dataStorage",
        label: "Data",
        type: "select",
        options: [
          ["new", "Nieuwe opslag"],
          ["existing", "Bestaande opslag"],
          ["none", "Nog geen"],
        ],
        required: true,
      },
      {
        key: "dataExisting",
        label: "Welke bestaande opslag",
        type: "text",
        showIf: (s) => s.dataStorage === "existing",
      },
    ],
  },
  {
    id: "auth",
    title: "Aanmelden",
    fields: [
      {
        key: "signIn",
        label: "Aanmelden",
        type: "select",
        options: [
          ["none", "Geen"],
          ["idp", "Identity provider die je noemt"],
          ["design", "Moet in dit project ontworpen worden"],
        ],
        required: true,
      },
      {
        key: "signInIdp",
        label: "Welke identity provider",
        type: "text",
        showIf: (s) => s.signIn === "idp",
      },
    ],
  },
  {
    id: "ui",
    title: "Interface",
    fields: [
      {
        key: "interface",
        label: "Interface",
        type: "select",
        options: [
          ["web", "Web-UI"],
          ["api", "Alleen API"],
          ["both", "Beide"],
        ],
        required: true,
      },
    ],
  },
  {
    id: "sensitivity",
    title: "Gevoeligheid",
    fields: [
      {
        key: "sensitivity",
        label: "Gevoeligheid van gegevens",
        type: "select",
        options: [
          ["business", "Gewone bedrijfsgegevens"],
          ["personal", "Persoonsgegevens"],
          ["regulated", "Gereguleerde gegevens"],
        ],
        required: true,
      },
    ],
  },
  {
    id: "demo",
    title: "Eerste demo",
    fields: [
      {
        key: "firstDemo",
        label: "Wat de eerste demo moet laten zien, in één zin",
        type: "textarea",
        required: true,
      },
    ],
  },
  {
    id: "constraints",
    title: "Randvoorwaarden",
    fields: [
      {
        key: "constraints",
        label: "Randvoorwaarden voor de architect (taal, leverancier, regio). Mag leeg.",
        type: "textarea",
      },
    ],
  },
  {
    id: "peers",
    title: "Gerelateerde projecten",
    fields: [
      {
        key: "peerSlug",
        label: "Slug van een gerelateerd project (optioneel)",
        type: "text",
      },
      {
        key: "peerOutbox",
        label: "Pad naar scrum/po-sync-out.json van die kloon (optioneel)",
        type: "text",
      },
    ],
  },
  {
    id: "merge",
    title: "Mergen",
    fields: [
      {
        key: "mergePolicy",
        label: "Wanneer mag een story op de standaardbranch landen?",
        type: "select",
        options: [
          ["after-demo", "Nadat ik de demo accepteer (standaard)"],
          ["when-done", "Zodra de definitie van klaar gehaald is"],
        ],
        required: true,
      },
    ],
  },
  {
    id: "businesscase",
    title: "Businesscase",
    fields: [
      {
        key: "bcProblem",
        label: "Aanleiding en probleem",
        type: "textarea",
        required: true,
      },
      {
        key: "bcBenefitOwner",
        label: "Wie de baten realiseert (naam of rol)",
        type: "text",
        required: true,
      },
      {
        key: "bcFundingBuild",
        label: "Dekking voor de bouw",
        type: "select",
        options: [
          ["present", "Aanwezig"],
          ["partial", "Deels"],
          ["missing", "Nog niet"],
        ],
        required: true,
      },
      {
        key: "bcFundingOps",
        label: "Dekking voor het beheer daarna",
        type: "select",
        options: [
          ["present", "Aanwezig"],
          ["partial", "Deels"],
          ["missing", "Nog niet"],
        ],
        required: true,
      },
      {
        key: "bcFundingOwner",
        label: "Wie die dekking geeft",
        type: "text",
        required: true,
      },
      {
        key: "bcLegal",
        label: "Wet- en regelgeving en deadlines. Mag leeg.",
        type: "textarea",
      },
    ],
  },
  {
    id: "ops",
    title: "Beheer",
    fields: [
      {
        key: "operationsOwner",
        label: "Wie het product straks in beheer neemt (naam of rol)",
        type: "text",
        required: true,
      },
    ],
  },
];

let index = 0;
const state = {};

function el(id) {
  return document.getElementById(id);
}

function visibleFields(step) {
  return step.fields.filter((f) => !f.showIf || f.showIf(state));
}

function render() {
  const step = steps[index];
  el("stepTitle").textContent = step.title;
  el("stepMeta").textContent = `Stap ${index + 1} van ${steps.length}`;
  const form = el("form");
  form.innerHTML = "";
  visibleFields(step).forEach((f) => {
    const wrap = document.createElement("div");
    const lab = document.createElement("label");
    lab.textContent = f.label;
    lab.setAttribute("for", f.key);
    wrap.appendChild(lab);
    let input;
    if (f.type === "select") {
      input = document.createElement("select");
      input.id = f.key;
      f.options.forEach(([val, label]) => {
        const o = document.createElement("option");
        o.value = val;
        o.textContent = label;
        input.appendChild(o);
      });
    } else if (f.type === "textarea") {
      input = document.createElement("textarea");
      input.id = f.key;
    } else {
      input = document.createElement("input");
      input.type = "text";
      input.id = f.key;
    }
    if (state[f.key] !== undefined) {
      input.value = state[f.key];
    }
    input.addEventListener("change", () => {
      state[f.key] = input.value;
      if (f.key === "codebase" || f.key === "infrastructure" || f.key === "dataStorage" || f.key === "signIn") {
        render();
      }
    });
    wrap.appendChild(input);
    form.appendChild(wrap);
  });
  el("btnBack").classList.toggle("hidden", index === 0);
  el("btnNext").classList.toggle("hidden", index === steps.length - 1);
  el("btnSubmit").classList.toggle("hidden", index !== steps.length - 1);
}

function collect() {
  const step = steps[index];
  visibleFields(step).forEach((f) => {
    const node = document.getElementById(f.key);
    if (node) state[f.key] = node.value;
  });
}

function validateStep() {
  collect();
  const step = steps[index];
  for (const f of visibleFields(step)) {
    if (f.required && !String(state[f.key] || "").trim()) {
      showMessage("Vul alle verplichte velden in.", true);
      return false;
    }
  }
  showMessage("", false);
  return true;
}

function showMessage(text, isErr) {
  const m = el("message");
  m.textContent = text;
  m.className = text ? (isErr ? "err" : "ok") : "";
}

function payloadFromState() {
  const peers = [];
  if (state.peerSlug && state.peerOutbox) {
    peers.push({ slug: state.peerSlug.trim(), outbox: state.peerOutbox.trim() });
  }
  return {
    projectName: state.projectName,
    outcome: state.outcome,
    audience: state.audience,
    codebase: state.codebase,
    existingRepo: state.existingRepo || "",
    board: { tool: state.boardTool, url: state.boardUrl },
    infrastructure: state.infrastructure,
    infrastructureExisting: state.infrastructureExisting || "",
    dataStorage: state.dataStorage,
    dataExisting: state.dataExisting || "",
    signIn: state.signIn,
    signInIdp: state.signInIdp || "",
    interface: state.interface,
    sensitivity: state.sensitivity,
    firstDemo: state.firstDemo,
    constraints: state.constraints || "",
    peers,
    mergePolicy: state.mergePolicy,
    businesscase: {
      problem: state.bcProblem,
      benefitOwner: state.bcBenefitOwner,
      fundingBuild: state.bcFundingBuild,
      fundingOps: state.bcFundingOps,
      fundingOwner: state.bcFundingOwner,
      legal: state.bcLegal || "",
    },
    operationsOwner: state.operationsOwner,
  };
}

async function submitIntake() {
  if (!validateStep()) return;
  const res = await fetch("/api/submit", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payloadFromState()),
  });
  const data = await res.json();
  if (!res.ok) {
    showMessage(data.error || "Versturen mislukt.", true);
    return;
  }
  showMessage(
    `Intake verstuurd. Projectslug: ${data.projectSlug}. Start daarna de initiatie in de scrumchat.`,
    false
  );
  el("review").classList.remove("hidden");
  el("initiation").classList.remove("hidden");
}

async function loadState() {
  const res = await fetch("/api/state");
  const data = await res.json();
  if (data.intake && data.intake.status === "submitted") {
    el("initiation").classList.remove("hidden");
    showMessage("Er staat al een ingestuurde intake. Je kunt tekeningen accepteren zodra het plan klaar is.", false);
  }
}

el("btnBack").addEventListener("click", () => {
  collect();
  if (index > 0) {
    index -= 1;
    render();
  }
});

el("btnNext").addEventListener("click", () => {
  if (!validateStep()) return;
  if (index < steps.length - 1) {
    index += 1;
    render();
  }
});

el("btnSubmit").addEventListener("click", (e) => {
  e.preventDefault();
  submitIntake();
});

el("btnAccept").addEventListener("click", async () => {
  const res = await fetch("/api/accept-initiation", { method: "POST" });
  const data = await res.json();
  if (res.ok) showMessage("Initiatie geaccepteerd. Epics en skills mogen nu starten.", false);
  else showMessage(data.error || "Mislukt.", true);
});

el("btnReject").addEventListener("click", async () => {
  const note = el("rejectNote").value.trim();
  if (!note) {
    showMessage("Geef een notitie bij terugsturen.", true);
    return;
  }
  const res = await fetch("/api/reject-initiation", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ note }),
  });
  if (res.ok) showMessage("Teruggestuurd naar de architect.", false);
});

render();
loadState();