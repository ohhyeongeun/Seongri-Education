(function () {
  "use strict";

  const STORAGE_KEY = "seongri_education_state_v1";
  const STAGE_KEYS = ["ipji", "geogyeong", "gungri", "yeokhaeng", "seongchal", "susin"];
  const STAGE_LABELS = {
    ipji: "입지(立志)",
    geogyeong: "거경(居敬)",
    gungri: "궁리(窮理)",
    yeokhaeng: "역행(力行)",
    seongchal: "성찰(省察)",
    susin: "수신(修身)"
  };

  const defaultState = {
    ipjiStatement: "",
    quoteIndex: 0,
    completedTasks: {},
    passedQuizzes: {},
    meditations: [],
    inquiries: [],
    reflections: []
  };

  const str = (v) => (typeof v === "string" ? v : "");
  const num = (v, d=0) => { const n=Number(v); return Number.isFinite(n)?n:d; };
  const boolMap = (v) => { const o={}; if(v&&typeof v==="object"&&!Array.isArray(v)) for(const [k,val] of Object.entries(v)) if(/^[A-Za-z0-9_-]+$/.test(k)) o[k]=Boolean(val); return o; };
  function sanitizeState(v) {
    const out = structuredClone(defaultState);
    if (!v || typeof v !== "object" || Array.isArray(v)) return out;
    out.ipjiStatement=str(v.ipjiStatement); out.quoteIndex=Math.max(0,Math.trunc(num(v.quoteIndex)));
    out.completedTasks=boolMap(v.completedTasks); out.passedQuizzes=boolMap(v.passedQuizzes);
    if(Array.isArray(v.meditations)) out.meditations=v.meditations.filter(x=>x&&typeof x==="object").map(x=>({date:str(x.date),minutes:num(x.minutes),mood:str(x.mood),note:str(x.note)}));
    if(Array.isArray(v.inquiries)) out.inquiries=v.inquiries.filter(x=>x&&typeof x==="object").map(x=>({date:str(x.date),title:str(x.title),bakhak:str(x.bakhak),simmun:str(x.simmun),sinsa:str(x.sinsa),myeongbyeon:str(x.myeongbyeon),dokhaeng:str(x.dokhaeng)}));
    if(Array.isArray(v.reflections)) out.reflections=v.reflections.filter(x=>x&&typeof x==="object").map(x=>{const scores={}; STAGE_KEYS.forEach(k=>scores[k]=Math.min(5,Math.max(0,num(x.scores&&x.scores[k],3)))); return {date:str(x.date),scores,average:(STAGE_KEYS.reduce((a,k)=>a+scores[k],0)/STAGE_KEYS.length).toFixed(2),jagyeom:str(x.jagyeom),ilsin:str(x.ilsin)};});
    return out;
  }
  function loadState() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) return structuredClone(defaultState);
      return sanitizeState(JSON.parse(raw));
    } catch (_) {
      return structuredClone(defaultState);
    }
  }

  let state = loadState();
  let activeStageId = "ipji";

  function saveState() {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
  }

  function escapeHtml(str) {
    return String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function todayIso() {
    const d = new Date();
    const pad = (n) => String(n).padStart(2, "0");
    return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())} ${pad(d.getHours())}:${pad(d.getMinutes())}`;
  }

  // Tabs
  function initTabs() {
    document.querySelectorAll(".nav-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        document.querySelectorAll(".nav-btn").forEach((b) => b.classList.remove("active"));
        document.querySelectorAll(".tab-panel").forEach((p) => p.classList.remove("active"));
        btn.classList.add("active");
        const panel = document.getElementById("tab-" + btn.dataset.tab);
        if (panel) panel.classList.add("active");
        if (btn.dataset.tab === "dashboard") renderDashboard();
      });
    });
  }

  // Quote Banner
  function renderDailyQuote() {
    const passages = window.SEONGRI_DATA.passages;
    const item = passages[state.quoteIndex % passages.length];
    document.getElementById("daily-quote-source").textContent = `${item.chapter} · ${item.stage}`;
    document.getElementById("daily-quote-hanja").textContent = item.hanja;
    document.getElementById("daily-quote-eonhae").textContent = item.eonhae;
    document.getElementById("daily-quote-modern").textContent = item.modern;
    document.getElementById("daily-quote-note").textContent = item.note;
  }

  // Radar Chart (SVG)
  function computeAverages() {
    const sums = {};
    STAGE_KEYS.forEach((k) => (sums[k] = 0));
    if (state.reflections.length === 0) {
      STAGE_KEYS.forEach((k) => (sums[k] = 3.0));
      return sums;
    }
    const recent = state.reflections.slice(0, 14);
    recent.forEach((r) => {
      STAGE_KEYS.forEach((k) => {
        sums[k] += Number(r.scores[k] || 3);
      });
    });
    STAGE_KEYS.forEach((k) => {
      sums[k] = Number((sums[k] / recent.length).toFixed(2));
    });
    return sums;
  }

  function renderRadar() {
    const avg = computeAverages();
    const cx = 140;
    const cy = 135;
    const maxR = 95;
    const angles = STAGE_KEYS.map((_, i) => -Math.PI / 2 + (i * 2 * Math.PI) / STAGE_KEYS.length);

    const gridLevels = [1, 2, 3, 4, 5].map((lv) => {
      const r = (lv / 5) * maxR;
      const pts = angles.map((a) => `${(cx + r * Math.cos(a)).toFixed(1)},${(cy + r * Math.sin(a)).toFixed(1)}`).join(" ");
      return `<polygon points="${pts}" fill="none" stroke="#d5cbb8" stroke-width="1" />`;
    }).join("");

    const axes = angles.map((a) => {
      const x2 = (cx + maxR * Math.cos(a)).toFixed(1);
      const y2 = (cy + maxR * Math.sin(a)).toFixed(1);
      return `<line x1="${cx}" y1="${cy}" x2="${x2}" y2="${y2}" stroke="#d5cbb8" stroke-width="1" />`;
    }).join("");

    const dataPts = STAGE_KEYS.map((k, i) => {
      const r = (avg[k] / 5) * maxR;
      const a = angles[i];
      return `${(cx + r * Math.cos(a)).toFixed(1)},${(cy + r * Math.sin(a)).toFixed(1)}`;
    }).join(" ");

    const labels = STAGE_KEYS.map((k, i) => {
      const a = angles[i];
      const lx = (cx + (maxR + 24) * Math.cos(a)).toFixed(1);
      const ly = (cy + (maxR + 20) * Math.sin(a)).toFixed(1);
      return `<text x="${lx}" y="${ly}" text-anchor="middle" dominant-baseline="middle" font-size="11.5" font-weight="600" fill="#1e2320">${STAGE_LABELS[k].split("(")[0]}</text>`;
    }).join("");

    document.getElementById("radar-container").innerHTML = `
      <svg width="280" height="270" viewBox="0 0 280 270" role="img" aria-label="6대 성리학 수양 역량 레이더 차트">
        ${gridLevels}
        ${axes}
        <polygon points="${dataPts}" fill="rgba(40, 94, 84, 0.25)" stroke="#285e54" stroke-width="2.5" />
        ${labels}
      </svg>
    `;

    document.getElementById("radar-legend").innerHTML = STAGE_KEYS.map(
      (k) => `<div><span>${STAGE_LABELS[k].split("(")[0]}</span><strong>${avg[k].toFixed(1)}</strong></div>`
    ).join("");
  }

  function countCompletedStages() {
    return window.SEONGRI_DATA.stages.filter((st) => {
      const doneTasks = st.tasks.every((_, idx) => Boolean(state.completedTasks[`${st.id}-${idx}`]));
      return doneTasks && Boolean(state.passedQuizzes[st.id]);
    }).length;
  }

  function renderDashboard() {
    renderDailyQuote();
    const completedStages = countCompletedStages();
    const totalMin = state.meditations.reduce((acc, m) => acc + Number(m.minutes || 0), 0);
    document.getElementById("stat-stages").textContent = `${completedStages} / 6`;
    document.getElementById("stat-meditation").textContent = `${totalMin}분`;
    document.getElementById("stat-meditation-count").textContent = `총 ${state.meditations.length}회 수련`;
    document.getElementById("stat-reflections").textContent = `${state.reflections.length}일`;
    document.getElementById("stat-inquiries-count").textContent = `궁리 탐구 ${state.inquiries.length}건`;

    document.getElementById("ipji-statement").value = state.ipjiStatement || "";
    renderRadar();

    const recentList = document.getElementById("recent-activity-list");
    if (state.reflections.length === 0) {
      recentList.innerHTML = `<li class="muted">아직 저장된 신독 성찰 기록이 없습니다. ‘신독 일일 성찰록’ 탭에서 첫 기록을 남겨보세요.</li>`;
    } else {
      recentList.innerHTML = state.reflections.slice(0, 4).map((r) => `
        <li>
          <strong>${escapeHtml(r.date)}</strong> · 평균 ${escapeHtml(r.average)}점<br/>
          <span class="muted">자겸: ${escapeHtml(r.jagyeom)}</span>
        </li>
      `).join("");
    }
  }

  // Reader
  function renderReader() {
    const bookFilter = document.getElementById("reader-book-filter").value;
    const q = document.getElementById("reader-search").value.trim().toLowerCase();
    const list = window.SEONGRI_DATA.passages.filter((p) => {
      const okBook = bookFilter === "all" || p.book === bookFilter;
      const hay = `${p.chapter} ${p.stage} ${p.hanja} ${p.eonhae} ${p.modern} ${p.note}`.toLowerCase();
      return okBook && (!q || hay.includes(q));
    });

    const container = document.getElementById("reader-list");
    if (list.length === 0) {
      container.innerHTML = `<p class="muted">검색어에 해당하는 원전 구절이 없습니다.</p>`;
      return;
    }

    container.innerHTML = list.map((p) => `
      <article class="passage-card">
        <div class="passage-meta">
          <span class="badge">${escapeHtml(p.chapter)}</span>
          <span class="muted">연계 단계: ${escapeHtml(p.stage)}</span>
        </div>
        <div class="passage-hanja">${escapeHtml(p.hanja)}</div>
        <div class="passage-eonhae">${escapeHtml(p.eonhae)}</div>
        <p><strong>현대 한국어:</strong> ${escapeHtml(p.modern)}</p>
        <p class="muted"><strong>수양 주석:</strong> ${escapeHtml(p.note)}</p>
      </article>
    `).join("");
  }

  // 6-Stage Curriculum
  function renderCurriculum() {
    const selector = document.getElementById("stage-selector");
    selector.innerHTML = window.SEONGRI_DATA.stages.map((st) => {
      const done = st.tasks.every((_, idx) => Boolean(state.completedTasks[`${st.id}-${idx}`])) && Boolean(state.passedQuizzes[st.id]);
      const cls = ["stage-pill", st.id === activeStageId ? "active" : "", done ? "completed" : ""].join(" ");
      return `
        <button class="${cls}" data-stage="${st.id}" type="button">
          <div class="muted">${st.order}단계</div>
          <strong>${st.name}(${st.hanja})</strong>
        </button>
      `;
    }).join("");

    selector.querySelectorAll(".stage-pill").forEach((btn) => {
      btn.addEventListener("click", () => {
        activeStageId = btn.dataset.stage;
        renderCurriculum();
      });
    });

    const st = window.SEONGRI_DATA.stages.find((s) => s.id === activeStageId);
    const detail = document.getElementById("stage-detail-card");
    const quizPassed = Boolean(state.passedQuizzes[st.id]);

    detail.innerHTML = `
      <span class="badge">${st.order}단계 · ${st.classic}</span>
      <h2 class="mt-12">${st.name}(${st.hanja}) — ${st.title}</h2>
      <p>${escapeHtml(st.summary)}</p>

      <h3>일상 실천 체크리스트</h3>
      <ul class="checklist">
        ${st.tasks.map((task, idx) => {
          const key = `${st.id}-${idx}`;
          const checked = state.completedTasks[key] ? "checked" : "";
          return `
            <li>
              <input type="checkbox" id="chk-${key}" data-task-key="${key}" ${checked} />
              <label for="chk-${key}">${escapeHtml(task)}</label>
            </li>
          `;
        }).join("")}
      </ul>

      <div class="quiz-box">
        <h3>단계 이해 확인 문답 ${quizPassed ? "✓ 통과" : ""}</h3>
        <p><strong>Q.</strong> ${escapeHtml(st.quiz.question)}</p>
        <div class="quiz-options">
          ${st.quiz.options.map((opt, idx) => `
            <button class="quiz-opt ${quizPassed && idx === st.quiz.answer ? "correct" : ""}" data-opt="${idx}" type="button">
              ${idx + 1}. ${escapeHtml(opt)}
            </button>
          `).join("")}
        </div>
        <p id="quiz-feedback" class="muted mt-12">${quizPassed ? escapeHtml(st.quiz.explanation) : ""}</p>
      </div>
    `;

    detail.querySelectorAll("input[type='checkbox']").forEach((cb) => {
      cb.addEventListener("change", () => {
        state.completedTasks[cb.dataset.taskKey] = cb.checked;
        saveState();
        renderCurriculum();
      });
    });

    detail.querySelectorAll(".quiz-opt").forEach((btn) => {
      btn.addEventListener("click", () => {
        const chosen = Number(btn.dataset.opt);
        const fb = document.getElementById("quiz-feedback");
        detail.querySelectorAll(".quiz-opt").forEach((b) => b.classList.remove("correct", "wrong"));
        if (chosen === st.quiz.answer) {
          btn.classList.add("correct");
          state.passedQuizzes[st.id] = true;
          saveState();
          fb.textContent = "정답입니다! " + st.quiz.explanation;
          renderCurriculum();
        } else {
          btn.classList.add("wrong");
          fb.textContent = "다시 한 번 원전의 취지를 생각해 보세요.";
        }
      });
    });
  }

  // Geogyeong Timer
  let selectedMinutes = 3;
  let remainingSeconds = 180;
  let timerHandle = null;
  let elapsedForBreath = 0;

  function formatSec(sec) {
    const m = String(Math.floor(sec / 60)).padStart(2, "0");
    const s = String(sec % 60).padStart(2, "0");
    return `${m}:${s}`;
  }

  function updateBreathVisual() {
    const circle = document.getElementById("breath-circle");
    const phaseEl = document.getElementById("breath-phase");
    const cycle = elapsedForBreath % 14; // 4s inhale, 4s hold, 6s exhale
    circle.classList.remove("inhale", "exhale");
    if (cycle < 4) {
      circle.classList.add("inhale");
      phaseEl.textContent = "들이마시기 (4초) · 마음을 모음";
    } else if (cycle < 8) {
      circle.classList.add("inhale");
      phaseEl.textContent = "고요히 머무름 (4초) · 정(靜)";
    } else {
      circle.classList.add("exhale");
      phaseEl.textContent = "길게 내쉬기 (6초) · 잡념 비움";
    }
  }

  function renderMeditations() {
    const ul = document.getElementById("meditation-log-list");
    if (state.meditations.length === 0) {
      ul.innerHTML = `<li class="muted">아직 저장된 정좌 수련 기록이 없습니다.</li>`;
      return;
    }
    ul.innerHTML = state.meditations.slice(0, 8).map((m) => `
      <li>
        <strong>${escapeHtml(m.date)}</strong> · ${escapeHtml(m.minutes)}분 · ${escapeHtml(m.mood)}
        ${m.note ? `<div class="muted">${escapeHtml(m.note)}</div>` : ""}
      </li>
    `).join("");
  }

  function initTimer() {
    const display = document.getElementById("timer-display");
    const phase = document.getElementById("breath-phase");

    document.querySelectorAll(".duration-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        if (timerHandle) return;
        document.querySelectorAll(".duration-btn").forEach((b) => b.classList.remove("active"));
        btn.classList.add("active");
        selectedMinutes = Number(btn.dataset.min);
        remainingSeconds = selectedMinutes * 60;
        display.textContent = formatSec(remainingSeconds);
        phase.textContent = "정제엄숙 · 준비";
      });
    });

    document.getElementById("btn-timer-start").addEventListener("click", () => {
      if (timerHandle) return;
      updateBreathVisual();
      timerHandle = setInterval(() => {
        if (remainingSeconds <= 0) {
          clearInterval(timerHandle);
          timerHandle = null;
          phase.textContent = "수련 완료 · 기록을 저장하세요";
          return;
        }
        remainingSeconds -= 1;
        elapsedForBreath += 1;
        display.textContent = formatSec(remainingSeconds);
        updateBreathVisual();
      }, 1000);
    });

    document.getElementById("btn-timer-pause").addEventListener("click", () => {
      if (timerHandle) {
        clearInterval(timerHandle);
        timerHandle = null;
        phase.textContent = "일시 정지됨";
      }
    });

    document.getElementById("btn-timer-reset").addEventListener("click", () => {
      if (timerHandle) {
        clearInterval(timerHandle);
        timerHandle = null;
      }
      elapsedForBreath = 0;
      remainingSeconds = selectedMinutes * 60;
      display.textContent = formatSec(remainingSeconds);
      phase.textContent = "정제엄숙 · 준비";
      document.getElementById("breath-circle").classList.remove("inhale", "exhale");
    });

    document.getElementById("btn-timer-complete").addEventListener("click", () => {
      const mood = document.getElementById("meditation-mood").value;
      const note = document.getElementById("meditation-note").value.trim();
      const practicedMin = Math.max(1, Math.round((selectedMinutes * 60 - remainingSeconds) / 60) || selectedMinutes);
      state.meditations.unshift({
        date: todayIso(),
        minutes: practicedMin,
        mood,
        note
      });
      saveState();
      document.getElementById("meditation-note").value = "";
      renderMeditations();
      renderDashboard();
    });
  }

  // Gungri 5-step Inquiry
  function renderInquiries() {
    const list = document.getElementById("gungri-list");
    if (state.inquiries.length === 0) {
      list.innerHTML = `<p class="muted">저장된 궁리 탐구록이 없습니다. 왼쪽 5단계 워크시트로 첫 윤리 탐구를 기록해 보세요.</p>`;
      return;
    }
    list.innerHTML = state.inquiries.map((item) => `
      <div class="record-card">
        <h4>${escapeHtml(item.title)}</h4>
        <p class="muted">${escapeHtml(item.date)}</p>
        <p><strong>박학:</strong> ${escapeHtml(item.bakhak)}</p>
        <p><strong>심문:</strong> ${escapeHtml(item.simmun)}</p>
        <p><strong>신사:</strong> ${escapeHtml(item.sinsa)}</p>
        <p><strong>명변:</strong> ${escapeHtml(item.myeongbyeon)}</p>
        <p><strong>독행:</strong> ${escapeHtml(item.dokhaeng)}</p>
      </div>
    `).join("");
  }

  function initGungri() {
    document.querySelectorAll(".dilemma-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const tpl = window.SEONGRI_DATA.dilemmaTemplates[Number(btn.dataset.idx)];
        if (!tpl) return;
        document.getElementById("g-title").value = tpl.title;
        document.getElementById("g-bakhak").value = tpl.bakhak;
        document.getElementById("g-simmun").value = tpl.simmun;
        document.getElementById("g-sinsa").value = tpl.sinsa;
        document.getElementById("g-myeongbyeon").value = tpl.myeongbyeon;
        document.getElementById("g-dokhaeng").value = tpl.dokhaeng;
      });
    });

    document.getElementById("gungri-form").addEventListener("submit", (e) => {
      e.preventDefault();
      state.inquiries.unshift({
        date: todayIso(),
        title: document.getElementById("g-title").value.trim(),
        bakhak: document.getElementById("g-bakhak").value.trim(),
        simmun: document.getElementById("g-simmun").value.trim(),
        sinsa: document.getElementById("g-sinsa").value.trim(),
        myeongbyeon: document.getElementById("g-myeongbyeon").value.trim(),
        dokhaeng: document.getElementById("g-dokhaeng").value.trim()
      });
      saveState();
      e.target.reset();
      renderInquiries();
      renderDashboard();
    });
  }

  // Seongchal Journal
  function renderReflections() {
    const list = document.getElementById("seongchal-list");
    if (state.reflections.length === 0) {
      list.innerHTML = `<p class="muted">아직 신독 성찰 기록이 없습니다. 오늘 하루의 마음을 정직하게 기록해 보세요.</p>`;
      return;
    }
    list.innerHTML = state.reflections.map((r) => `
      <div class="record-card">
        <h4>${escapeHtml(r.date)} · 평균 ${escapeHtml(r.average)} / 5.0</h4>
        <p class="muted">입지 ${escapeHtml(r.scores.ipji)} · 거경 ${escapeHtml(r.scores.geogyeong)} · 궁리 ${escapeHtml(r.scores.gungri)} · 역행 ${escapeHtml(r.scores.yeokhaeng)} · 성찰 ${escapeHtml(r.scores.seongchal)} · 수신 ${escapeHtml(r.scores.susin)}</p>
        <p><strong>자겸(自慊):</strong> ${escapeHtml(r.jagyeom)}</p>
        <p><strong>일신(日新):</strong> ${escapeHtml(r.ilsin)}</p>
      </div>
    `).join("");
  }

  function initSeongchal() {
    STAGE_KEYS.forEach((k) => {
      const input = document.getElementById("sc-" + k);
      const out = document.getElementById("val-" + k);
      input.addEventListener("input", () => {
        out.textContent = input.value;
      });
    });

    document.getElementById("seongchal-form").addEventListener("submit", (e) => {
      e.preventDefault();
      const scores = {};
      let total = 0;
      STAGE_KEYS.forEach((k) => {
        scores[k] = Number(document.getElementById("sc-" + k).value);
        total += scores[k];
      });
      state.reflections.unshift({
        date: todayIso(),
        scores,
        average: (total / STAGE_KEYS.length).toFixed(2),
        jagyeom: document.getElementById("sc-jagyeom").value.trim(),
        ilsin: document.getElementById("sc-ilsin").value.trim()
      });
      saveState();
      document.getElementById("sc-jagyeom").value = "";
      document.getElementById("sc-ilsin").value = "";
      renderReflections();
      renderDashboard();
    });
  }

  // Export / Import & Misc
  function initGlobalActions() {
    document.getElementById("btn-next-quote").addEventListener("click", () => {
      state.quoteIndex = (state.quoteIndex + 1) % window.SEONGRI_DATA.passages.length;
      saveState();
      renderDailyQuote();
    });

    document.getElementById("btn-save-ipji").addEventListener("click", () => {
      state.ipjiStatement = document.getElementById("ipji-statement").value.trim();
      saveState();
      const msg = document.getElementById("ipji-saved-msg");
      msg.textContent = "입지문이 저장되었습니다.";
      setTimeout(() => (msg.textContent = ""), 2500);
    });

    document.getElementById("reader-book-filter").addEventListener("change", renderReader);
    document.getElementById("reader-search").addEventListener("input", renderReader);

    document.getElementById("btn-export").addEventListener("click", () => {
      const blob = new Blob([JSON.stringify(state, null, 2)], { type: "application/json" });
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = "seongri_cultivation_journal.json";
      a.click();
      URL.revokeObjectURL(url);
    });

    document.getElementById("input-import").addEventListener("change", (e) => {
      const file = e.target.files[0];
      if (!file) return;
      const reader = new FileReader();
      reader.onload = () => {
        try {
          const imported = JSON.parse(reader.result);
          state = sanitizeState(imported);
          saveState();
          renderAll();
          alert("수양 기록을 성공적으로 불러왔습니다.");
        } catch (_) {
          alert("올바른 JSON 파일이 아닙니다.");
        }
      };
      reader.readAsText(file, "utf-8");
    });
  }

  function renderAll() {
    renderDashboard();
    renderReader();
    renderCurriculum();
    renderMeditations();
    renderInquiries();
    renderReflections();
  }

  document.addEventListener("DOMContentLoaded", () => {
    initTabs();
    initTimer();
    initGungri();
    initSeongchal();
    initGlobalActions();
    renderAll();
  });
})();
