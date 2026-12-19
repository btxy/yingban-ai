/* ============================================================
   英伴 AI · 智能英语学习陪练 APP
   前端主程序：原生 JS 单页应用，可被 Capacitor 打包为移动 APP
   ============================================================ */
"use strict";

/* ---------------- 环境配置 ---------------- */
const IS_NATIVE = !!(window.Capacitor && window.Capacitor.isNativePlatform &&
                     window.Capacitor.isNativePlatform());
// 真机 APP：默认连接云端后端（Render 免费服务）；连不上时可在「设置-服务器地址」里改成新地址。
const DEFAULT_SERVER = IS_NATIVE ? "https://yingban-ai.onrender.com" : "";

const Config = {
  get server() {
    return localStorage.getItem("yingban_server") || DEFAULT_SERVER;
  },
  set server(v) {
    localStorage.setItem("yingban_server", v.replace(/\/$/, ""));
  },
};

/* ---------------- 工具函数 ---------------- */
const $ = (id) => document.getElementById(id);
const esc = (s) => String(s == null ? "" : s)
  .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
  .replace(/"/g, "&quot;").replace(/'/g, "&#39;");
const nl2br = (s) => esc(s).replace(/\n/g, "<br>");
const today = () => new Date().toISOString().slice(0, 10);
const timeStr = (s) => s ? String(s).replace("T", " ").slice(0, 16) : "";

function toast(msg, type = "") {
  const el = $("toast");
  el.textContent = msg;
  el.className = "toast show " + type;
  clearTimeout(el._t);
  el._t = setTimeout(() => { el.className = "toast"; }, 2200);
}

function speak(text, rate = 0.9) {
  if (!("speechSynthesis" in window)) { toast("当前设备不支持语音朗读"); return; }
  try {
    speechSynthesis.cancel();
    const u = new SpeechSynthesisUtterance(String(text).slice(0, 500));
    u.lang = "en-US"; u.rate = rate;
    speechSynthesis.speak(u);
  } catch (e) { toast("语音朗读失败"); }
}

// 通过 data-text 传递长文本，避免内联事件中的引号转义问题
function speakFromEl(el) { speak(el.dataset.text || ""); }

function showAchievements(list) {
  if (!list || !list.length) return;
  const a = list[0];
  const el = $("achieveToast");
  el.innerHTML = `<div class="at-title">${esc(a.icon)} 解锁新成就：${esc(a.name)}</div>
                  <div class="at-desc">${esc(a.description)}</div>`;
  el.classList.remove("hidden");
  requestAnimationFrame(() => el.classList.add("show"));
  clearTimeout(el._t);
  el._t = setTimeout(() => {
    el.classList.remove("show");
    setTimeout(() => el.classList.add("hidden"), 300);
  }, 3200);
}

/* ---------------- API 层 ---------------- */
const Api = {
  token: localStorage.getItem("yingban_token") || "",
  async request(path, options = {}) {
    const headers = { "Content-Type": "application/json" };
    if (this.token) headers["Authorization"] = "Bearer " + this.token;
    const base = Config.server;
    let resp;
    try {
      resp = await fetch(base + "/api" + path, { ...options, headers });
    } catch (e) {
      throw new Error("无法连接服务器，请检查网络或在设置中配置服务器地址");
    }
    let data = {};
    try { data = await resp.json(); } catch (e) { /* ignore */ }
    if (!resp.ok) {
      const msg = (data && data.detail) || "请求失败，请稍后重试";
      if (resp.status === 401) { App.logout(true); throw new Error("登录已过期，请重新登录"); }
      throw new Error(typeof msg === "string" ? msg : JSON.stringify(msg));
    }
    return data;
  },
  get(p) { return this.request(p); },
  post(p, b) { return this.request(p, { method: "POST", body: JSON.stringify(b || {}) }); },
  del(p) { return this.request(p, { method: "DELETE" }); },
  async upload(file) {
    const fd = new FormData();
    fd.append("file", file);
    const headers = {};
    if (this.token) headers["Authorization"] = "Bearer " + this.token;
    const resp = await fetch(Config.server + "/api/vision/upload", { method: "POST", headers, body: fd });
    const data = await resp.json();
    if (!resp.ok) throw new Error(data.detail || "图片上传失败");
    return data;
  },
};

/* ---------------- 菜单定义 ---------------- */
const NAV = [
  { id: "home", label: "学习首页", icon: "🏠", group: "概览", tab: true },
  { id: "speech", label: "AI 口语", icon: "🎙️", group: "学习", tab: true },
  { id: "essay", label: "作文批改", icon: "✍️", group: "学习", tab: true },
  { id: "practice", label: "学习训练", icon: "📝", group: "学习", tab: true },
  { id: "vision", label: "识图单词", icon: "📷", group: "创新功能", tab: true },
  { id: "learn", label: "背单词", icon: "📖", group: "创新功能", tab: true },
  { id: "vocab", label: "我的生词本", icon: "📚", group: "创新功能" },
  { id: "game", label: "单词游戏", icon: "🎮", group: "创新功能" },
  { id: "review", label: "智能复习", icon: "🔁", group: "创新功能" },
  { id: "checkin", label: "每日打卡", icon: "📅", group: "创新功能" },
  { id: "wrong", label: "错题本", icon: "❌", group: "学习数据" },
  { id: "report", label: "学习报告", icon: "📊", group: "学习数据" },
  { id: "profile", label: "个人中心", icon: "👤", group: "账户", tab: true },
];
const PAGE_META = {
  home: ["学习首页", "今天也要加油哦"], speech: ["AI 口语陪练", "开口表达，即时反馈"],
  essay: ["AI 作文批改", "从词汇到结构全方位点评"], practice: ["学习训练", "单词 · 翻译 · 长难句 · 阅读"],
  vision: ["识图背单词", "拍一张照片，收获一组生词"], learn: ["背单词", "翻卡记忆，1860+ 高频词"], vocab: ["我的生词本", "艾宾浩斯记忆管理"],
  game: ["单词游戏", "寓教于乐，边玩边记"], review: ["智能复习", "科学间隔，记得更牢"],
  checkin: ["每日打卡", "坚持是看得见的成长"], wrong: ["错题本", "查漏补缺，逐个击破"],
  report: ["学习报告", "数据揭示你的进步"], profile: ["个人中心", "资料与设置"],
  teacher: ["教师工作台", "班级学情画像 · 错题归因 · 学情预警"], admin: ["管理控制台", "数据总览 · 内容审计 · 系统健康"],
};

/* ---------------- 页面渲染函数集合 ---------------- */
const Pages = {};

/* ========== 首页 ========== */
Pages.home = async function () {
  const [checkin, reviewStats, overview, vocab, daily] = await Promise.all([
    Api.get("/gamify/checkin/status").catch(() => ({})),
    Api.get("/game/review/stats").catch(() => ({})),
    Api.get("/gamify/report/overview").catch(() => ({ stats: {} })),
    Api.get("/vision/vocab/list").catch(() => ({ cards: [] })),
    Api.get("/gamify/report/daily?days=7").catch(() => ({ days: [] })),
  ]);
  const s = overview.stats || {};
  const funcs = [
    ["speech", "🎙️", "#EEF2FF", "AI口语"], ["essay", "✍️", "#ECFDF5", "作文批改"],
    ["practice", "📝", "#FFF7ED", "学习训练"], ["vision", "📷", "#FDF2F8", "识图单词"],
    ["learn", "📖", "#EDE9FE", "背单词"], ["game", "🎮", "#F5F3FF", "单词游戏"],
    ["review", "🔁", "#E0F2FE", "智能复习"], ["checkin", "📅", "#FFFBEB", "每日打卡"],
    ["report", "📊", "#F1F5F9", "学习报告"],
  ];
  const maxV = Math.max(1, ...(daily.days || []).map(d => d.words + d.conversations + d.practices));
  const bars = (daily.days || []).map(d => {
    const v = d.words + d.conversations + d.practices;
    return `<div class="chart-col"><div class="chart-value">${v || ""}</div>
      <div class="chart-bar" style="height:${Math.max(3, v / maxV * 100)}%"></div>
      <div class="chart-label">${esc(d.date.slice(5))}</div></div>`;
  }).join("");

  return `
    <div class="hero">
      <div class="hero-greet">你好，${esc(App.user.real_name || App.user.username)} 👋</div>
      <div class="hero-desc">坚持学习第 <b>${s.study_days || 0}</b> 天，累计学习 ${s.total_minutes || 0} 分钟</div>
      <div class="hero-stats">
        <div><div class="hero-stat-num">${s.vocab_count || 0}</div><div class="hero-stat-label">生词收藏</div></div>
        <div><div class="hero-stat-num">${s.chat_count || 0}</div><div class="hero-stat-label">口语练习</div></div>
        <div><div class="hero-stat-num">${s.achievement_count || 0}</div><div class="hero-stat-label">成就徽章</div></div>
      </div>
    </div>

    <div class="section-title">快捷入口</div>
    <div class="grid-func">
      ${funcs.map(f => `<button class="func-item" onclick="App.navigate('${f[0]}')">
        <span class="func-icon" style="background:${f[2]}">${f[1]}</span>
        <span class="func-label">${f[3]}</span></button>`).join("")}
    </div>

    <div class="section-title">今日任务</div>
    <div class="card">
      <div class="list-item" onclick="App.navigate('review')" style="cursor:pointer">
        <div style="display:flex;align-items:center;gap:12px">
          <span style="font-size:26px">🔁</span>
          <div style="flex:1"><div class="list-title">待复习单词</div><div class="list-meta">科学依据艾宾浩斯记忆曲线</div></div>
          <span class="tag tag-red">${reviewStats.due || 0} 个</span>
        </div>
      </div>
      <div class="list-item" onclick="App.navigate('checkin')" style="cursor:pointer">
        <div style="display:flex;align-items:center;gap:12px">
          <span style="font-size:26px">📅</span>
          <div style="flex:1"><div class="list-title">每日打卡</div><div class="list-meta">连续打卡 ${checkin.streak || 0} 天</div></div>
          <span class="tag ${checkin.checked_today ? 'tag-green' : 'tag-amber'}">${checkin.checked_today ? "已完成" : "去打卡"}</span>
        </div>
      </div>
    </div>

    <div class="section-title">近 7 天学习活跃度</div>
    <div class="card"><div class="chart-wrap">${bars}</div>
      <div style="text-align:center;font-size:11px;color:var(--text-3);margin-top:8px">单词 + 口语 + 训练 次数</div>
    </div>

    ${(vocab.cards || []).length ? `<div class="section-title">最近收藏的生词</div>
      <div class="card">${vocab.cards.slice(0, 3).map(c => `
        <div class="list-item" style="display:flex;align-items:center">
          <div style="flex:1"><div class="list-title">${esc(c.word)} <span class="word-badge">${esc(c.source)}</span></div>
          <div class="list-meta">${esc(c.meaning)}</div></div>
          <button class="icon-btn" onclick="speak('${esc(c.word)}')">🔊</button>
        </div>`).join("")}</div>` : ""}
  `;
};

/* ========== 口语陪练 ========== */
Pages.speech = async function () {
  const scenes = await Api.get("/speech/scenes");
  const scene = App.state.scene || scenes.scenes[0];
  const msgs = App.state.chat || [];
  return `
    <div class="card">
      <div class="chips">${scenes.scenes.map(s => `<button class="chip ${s === scene ? "active" : ""}"
        onclick="App.setScene('${esc(s)}')">${esc(s)}</button>`).join("")}</div>
      <div style="display:flex;gap:8px">
        <button class="btn btn-ghost btn-sm" onclick="App.newChat()">＋ 新会话</button>
        <button class="btn btn-ghost btn-sm" onclick="App.chatHistory()">📜 历史会话</button>
      </div>
    </div>
    <div class="chat-wrap">
      <div class="chat-box" id="chatBox">
        ${msgs.length ? msgs.map(m => `
          <div class="msg ${m.role}">
            <div>${nl2br(m.content)}</div>
            ${m.feedback ? `<div class="feedback">💡 ${nl2br(m.feedback)}</div>` : ""}
            ${m.role === "ai" ? `<div class="msg-actions"><button class="btn btn-ghost btn-sm" onclick="speak('${esc(m.content).replace(/'/g, "\\'")}')">🔊 朗读</button></div>` : ""}
          </div>`).join("") : `<div class="empty"><span class="empty-icon">🎙️</span>选择场景，说一句英文开始练习吧！</div>`}
      </div>
      <div class="chat-input-row">
        <button class="icon-btn" id="micBtn" onclick="App.toggleMic()" title="语音输入">🎤</button>
        <input id="chatInput" placeholder="输入英文，回车发送..." autocomplete="off"
               onkeydown="if(event.key==='Enter')App.sendChat()" />
        <button class="btn btn-primary" onclick="App.sendChat()">发送</button>
      </div>
    </div>
  `;
};

/* ========== 作文批改 ========== */
Pages.essay = async function () {
  const types = await Api.get("/essay/types");
  const t = App.state.essayType || types.types[0];
  const result = App.state.essayResult;
  return `
    <div class="card">
      <div class="form-row"><label>作文类型</label>
        <div class="chips">${types.types.map(x => `<button class="chip ${x === t ? "active" : ""}"
          onclick="App.state.essayType='${esc(x)}';App.render()">${esc(x)}</button>`).join("")}</div>
      </div>
      <div class="form-row"><label>作文内容（至少 10 个字符）</label>
        <textarea id="essayContent" placeholder="在这里写下你的英文作文，AI 将从词汇、句式、结构等维度给出点评...">${esc(App.state.essayText || "")}</textarea>
      </div>
      <button class="btn btn-primary btn-block" onclick="App.submitEssay()">🤖 提交 AI 批改</button>
    </div>
    ${result ? `
      <div class="score-hero"><div class="score-num">${result.score}</div><div class="score-label">综合得分 · ${result.word_count} 词</div></div>
      <div class="result-block blue"><h4>📝 教师点评</h4><p>${nl2br(result.comment)}</p></div>
      <div class="result-block amber"><h4>🔤 词汇升级建议</h4><p>${nl2br(result.upgrade_tip)}</p></div>
      <div class="result-block green"><h4>✨ 润色改写参考</h4>
        <p>${nl2br(result.rewrite)}</p>
        <button class="btn btn-ghost btn-sm" style="margin-top:8px" data-text="${esc(String(result.rewrite).slice(0, 400))}" onclick="speakFromEl(this)">🔊 朗读范文</button>
      </div>` : ""}
    <div class="section-title">批改历史</div>
    <div class="card" id="essayHistory"><div class="empty">加载中...</div></div>
  `;
};

/* ========== 学习训练 ========== */
Pages.practice = async function () {
  const tab = App.state.practiceTab || "word";
  let body = "";
  if (tab === "word") {
    const d = await Api.get("/practice/word/random").catch(() => ({ data: {} }));
    const q = d.data;
    App.state.wordAnswer = q.answer;
    App.state.wordQuestion = q.sentence;
    body = `<div class="card">
      <div class="tag tag-blue">单词填空</div>
      <p style="font-size:17px;font-weight:600;margin:14px 0;line-height:1.8">${esc(q.sentence)}</p>
      <p style="color:var(--text-2);font-size:13px">提示：${esc(q.meaning)}</p>
      <div class="form-row" style="margin-top:12px"><input id="practiceInput" placeholder="填入正确单词" autocomplete="off" /></div>
      <button class="btn btn-primary btn-block" onclick="App.submitPractice('word')">提交答案</button>
      <div id="practiceFeedback"></div>
    </div>`;
  } else if (tab === "translate") {
    const d = await Api.get("/practice/word/translate").catch(() => ({ data: {} }));
    const q = d.data;
    App.state.translateAnswer = q.answer;
    App.state.translateQuestion = q.question;
    body = `<div class="card">
      <div class="tag tag-green">翻译训练</div>
      <p style="font-size:16px;font-weight:600;margin:14px 0;line-height:1.8">${esc(q.question)}</p>
      <div class="form-row"><textarea id="practiceInput" placeholder="写出你的英文翻译..."></textarea></div>
      <button class="btn btn-primary btn-block" onclick="App.submitPractice('translate')">提交答案</button>
      <div id="practiceFeedback"></div>
    </div>`;
  } else if (tab === "sentence") {
    const d = await Api.get("/practice/sentence").catch(() => ({ data: {} }));
    const q = d.data;
    body = `<div class="card">
      <div class="tag tag-amber">长难句解析</div>
      <p style="font-size:16px;font-weight:600;margin:14px 0;line-height:1.9">${esc(q.sentence)}</p>
      <button class="btn btn-ghost btn-sm" data-text="${esc(String(q.sentence).slice(0, 400))}" onclick="speakFromEl(this)">🔊 朗读句子</button>
      <div class="result-block blue" style="margin-top:14px"><h4>结构分析与翻译</h4><p>${nl2br(q.analysis)}</p></div>
      <button class="btn btn-primary btn-block" onclick="App.render()">换一句</button>
    </div>`;
  } else {
    const d = await Api.get("/practice/reading").catch(() => ({ data: {} }));
    const q = d.data;
    App.state.readingAnswers = (q.questions || []).map(x => x.answer);
    App.state.readingText = q.title;
    body = `<div class="card">
      <div class="tag tag-red">阅读理解</div>
      <h3 style="margin:12px 0 8px">${esc(q.title)}</h3>
      <div class="passage" style="background:#F8FAFC;border-radius:12px;padding:14px;line-height:1.9;font-size:14px">${esc(q.passage)}</div>
      ${(q.questions || []).map((item, i) => `
        <div class="q-item" style="margin-top:14px;padding:12px;border:1px solid var(--border);border-radius:12px">
          <div style="font-weight:600;margin-bottom:8px">${i + 1}. ${esc(item.q)}</div>
          ${item.options.map((o, j) => `<label style="display:block;padding:7px 10px;border-radius:8px;cursor:pointer"
            onclick="App.selectOption(${i},${j})"><input type="radio" name="q${i}" value="${j}" /> ${esc(o)}</label>`).join("")}
        </div>`).join("")}
      <button class="btn btn-primary btn-block" style="margin-top:14px" onclick="App.submitReading()">提交答案</button>
      <div id="practiceFeedback"></div>
    </div>`;
  }
  return `
    <div class="chips">
      ${[["word", "单词填空"], ["translate", "翻译训练"], ["sentence", "长难句"], ["reading", "阅读理解"]]
        .map(t => `<button class="chip ${t[0] === tab ? "active" : ""}" onclick="App.state.practiceTab='${t[0]}';App.render()">${t[1]}</button>`).join("")}
    </div>${body}`;
};

/* ========== 识图背单词（创新） ========== */
Pages.vision = async function () {
  const r = App.state.visionResult;
  return `
    <div class="card">
      <div class="upload-zone" onclick="document.getElementById('imageInput').click()">
        <div class="upload-icon">📷</div>
        <div class="upload-title">拍照 / 选择图片识词</div>
        <div class="upload-sub">支持教材、试卷、路牌等英文图片 · 点击上传</div>
      </div>
      <input id="imageInput" type="file" accept="image/*" class="hidden" onchange="App.handleImage(event)" />
      <div id="imagePreview"></div>
      <div class="form-row" style="margin-top:14px">
        <label>图片中的英文文字（可编辑，用于精确识别）</label>
        <textarea id="ocrText" class="ocr-textarea" placeholder="拍照后自动识别填入；若设备不支持识别，可手动输入图片中的英文...">${esc(App.state.ocrText || "")}</textarea>
      </div>
      <button class="btn btn-primary btn-block" onclick="App.extractWords()">🔍 识别并提取单词</button>
    </div>
      <div class="result-block blue" style="font-size:12px">
      💡 <b>工作原理：</b>拍照后由本地 OCR 引擎（Tesseract.js，离线可用）自动识别图中英文并填入下方文本框，
      再由服务端完成词库匹配、释义补全与音标标注。识别结果可编辑，识别不准时可直接修改后提取。
    </div>
    ${r ? `<div class="section-title">识别结果（${r.words.length} 个候选词）</div>
      <div class="card">${r.words.map(w => `
        <div class="word-card">
          <div class="word-card-main">
            <div class="word-card-word">${esc(w.word)} <span class="word-card-phonetic">${esc(w.phonetic)}</span></div>
            <div class="word-card-meaning">${esc(w.meaning)}</div>
            ${w.example ? `<div class="word-card-example">${esc(w.example)}</div>` : ""}
          </div>
          <button class="btn btn-primary btn-sm" onclick="App.addVocab('${esc(w.word)}','${esc(w.meaning).replace(/'/g, "\\'")}','${esc(w.example).replace(/'/g, "\\'")}','${esc(w.phonetic)}')">＋收藏</button>
          <button class="icon-btn" onclick="speak('${esc(w.word)}')">🔊</button>
        </div>`).join("")}</div>` : ""}
    <div class="section-title">词库快速查询</div>
    <div class="card">
      <div style="display:flex;gap:8px"><input id="wordSearch" class="ocr-textarea" style="flex:1;min-height:44px"
        placeholder="输入单词或释义搜索" onkeydown="if(event.key==='Enter')App.searchWord()" />
        <button class="btn btn-ghost" onclick="App.searchWord()">搜索</button></div>
      <div id="wordSearchResult"></div>
    </div>
  `;
};

/* ========== 背单词（创新功能） ========== */
Pages.learn = async function () {
  const [levels, stats] = await Promise.all([
    Api.get("/learn/levels").catch(() => ({ levels: [], total: 0 })),
    Api.get("/learn/stats").catch(() => ({})),
  ]);
  const cur = App.state.learnLevel || "intermediate";
  const cards = App.state.learnCards || [];
  const idx = App.state.learnIdx || 0;
  const card = cards[idx];
  const revealed = App.state.learnRevealed;
  return `
    <div class="stat-grid">
      <div class="stat-box"><div class="stat-box-num">${stats.learned || 0}</div><div class="stat-box-label">已学单词</div></div>
      <div class="stat-box"><div class="stat-box-num" style="color:var(--success)">${stats.familiar || 0}</div><div class="stat-box-label">已认识</div></div>
      <div class="stat-box"><div class="stat-box-num" style="color:var(--warning)">${stats.unknown || 0}</div><div class="stat-box-label">待巩固</div></div>
      <div class="stat-box"><div class="stat-box-num">${stats.bank_total || levels.total || 0}</div><div class="stat-box-label">词库总量</div></div>
    </div>

    <div class="section-title">选择词库</div>
    <div class="chips">${(levels.levels || []).map(l => `<button class="chip ${l.id === cur ? "active" : ""}"
      onclick="App.switchLearnLevel('${l.id}')">${esc(l.name)} (${l.count})</button>`).join("")}</div>

    <div class="section-title">卡片记忆</div>
    ${!card ? `<div class="card"><div class="empty"><span class="empty-icon">📖</span>选择词库后开始背诵，每次 10 个单词</div>
      <button class="btn btn-primary btn-block" onclick="App.loadLearnCards(false)">开始背单词</button>
      <button class="btn btn-ghost btn-block" style="margin-top:8px" onclick="App.loadLearnCards(true)">只背「待巩固」的词</button></div>`
      : `<div class="card">
        <div class="game-progress">第 ${idx + 1} / ${cards.length} 个 · 已认识 ${cards.slice(0, idx).filter(c => c.familiar).length} 个</div>
        <div class="flash-card" onclick="App.toggleLearnReveal()">
          <div class="flash-word">${esc(card.word)}</div>
          <div class="flash-phonetic">${esc(card.phonetic)}</div>
          <div class="flash-answer ${revealed ? "" : "hidden"}">
            <div class="flash-meaning">${esc(card.meaning)}</div>
            ${card.example ? `<div class="flash-example">${esc(card.example)}</div>` : ""}
          </div>
          <div class="flash-hint">${revealed ? "点击卡片收起释义" : "点击卡片翻面看释义"}</div>
        </div>
        <div style="display:flex;gap:8px;margin-top:12px">
          <button class="icon-btn" onclick="speak('${esc(card.word)}')" title="朗读">🔊</button>
          <button class="btn btn-ghost" style="flex:1" onclick="App.markLearn(false)">不认识</button>
          <button class="btn btn-primary" style="flex:1" onclick="App.markLearn(true)">认识</button>
        </div>
        <button class="btn btn-ghost btn-block" style="margin-top:8px" onclick="App.favoriteLearnWord()">＋ 加入生词本（进复习计划）</button>
      </div>`}
    <div class="result-block blue" style="font-size:12px">
      💡 <b>记忆方法：</b>先看单词回想释义，点击卡片翻面对照，再选「认识 / 不认识」。
      标记不认识的词可用上方「只背待巩固」反复强化，也可加入生词本按艾宾浩斯间隔复习。
    </div>
  `;
};

/* ========== 生词本 ========== */
Pages.vocab = async function () {
  const d = await Api.get("/vision/vocab/list");
  const cards = d.cards || [];
  return `
    <div class="card">
      <div class="card-head"><div class="card-title">📚 共 ${cards.length} 个生词</div>
        <button class="btn btn-ghost btn-sm" onclick="App.openAddVocab()">＋ 手动添加</button></div>
      ${cards.length ? cards.map(c => `
        <div class="word-card ${c.mastery >= 4 ? "flip" : ""}">
          <div class="word-card-main">
            <div class="word-card-word">${esc(c.word)} <span class="word-card-phonetic">${esc(c.phonetic)}</span></div>
            <div class="word-card-meaning">${esc(c.meaning)}</div>
            ${c.example ? `<div class="word-card-example">${esc(c.example)}</div>` : ""}
            <div class="mastery-dots">${[1,2,3,4,5].map(i => `<span class="mastery-dot ${i <= c.mastery ? "on" : ""}"></span>`).join("")}
              <span style="font-size:10px;color:var(--text-3);margin-left:6px">掌握度 ${c.mastery}/5 · 复习 ${c.review_count} 次</span></div>
          </div>
          <div style="display:flex;flex-direction:column;gap:6px">
            <button class="icon-btn" onclick="speak('${esc(c.word)}')">🔊</button>
            <button class="icon-btn" onclick="App.deleteVocab(${c.id})" style="font-size:14px">🗑</button>
          </div>
        </div>`).join("") : `<div class="empty"><span class="empty-icon">📚</span>生词本还是空的，去识图背单词添加吧！</div>`}
    </div>`;
};

/* ========== 单词游戏 ========== */
Pages.game = async function () {
  const types = await Api.get("/game/types");
  const best = await Api.get("/game/mybest").catch(() => ({ list: [] }));
  const board = await Api.get("/game/leaderboard?limit=10").catch(() => ({ list: [] }));
  const cur = App.state.gameType || "choice";
  const q = App.state.gameQuestion;
  return `
    <div class="chips">${types.types.map(t => `<button class="chip ${t.code === cur ? "active" : ""}"
      onclick="App.startGame('${t.code}')">${t.icon} ${t.name}</button>`).join("")}</div>
    ${q ? `<div class="card">
      <div class="game-progress">第 ${App.state.gameIdx + 1} / ${App.state.gameTotal} 题 · 得分 ${App.state.gameScore}</div>
      <div class="game-prompt">${esc(q.prompt)}</div>
      <button class="btn btn-ghost btn-sm" onclick="speak('${esc(q.word || q.answer)}')">🔊 听发音</button>
      ${q.options ? `<div class="game-options">${q.options.map((o, i) => `
        <button class="game-opt" id="gopt${i}" onclick="App.answerGame(${i},'${esc(o).replace(/'/g, "\\'")}')">${esc(o)}</button>`).join("")}</div>` : ""}
      ${q.letters ? `<div class="spell-target" id="spellTarget">${"＿".repeat((q.answer || "").length)}</div>
        <div class="letter-pool">${q.letters.map((l, i) => `<button class="letter-tile" id="lt${i}" onclick="App.pickLetter(${i},'${l}')">${l}</button>`).join("")}</div>
        <button class="btn btn-primary btn-block" onclick="App.submitSpell()">确认拼写</button>` : ""}
      <div id="gameFeedback" style="text-align:center;margin-top:10px;font-weight:600"></div>
    </div>` : `<div class="card">
      <div class="empty"><span class="empty-icon">🎮</span>选择上方游戏类型开始挑战！</div>
      <button class="btn btn-primary btn-block" onclick="App.startGame('${cur}')">开始游戏（10 题）</button>
    </div>`}
    <div class="section-title">我的最佳成绩</div>
    <div class="card">${best.list.length ? best.list.map(b => `
      <div class="list-item" style="display:flex"><span style="flex:1">${esc(b.game_type)}</span>
      <b style="color:var(--primary)">${b.best} 分</b><span style="color:var(--text-3);font-size:12px;margin-left:10px">${b.plays} 局</span></div>`).join("")
      : `<div class="empty">还没有成绩，快来挑战吧</div>`}</div>
    <div class="section-title">🏆 排行榜</div>
    <div class="card">${board.list.length ? board.list.map((r, i) => `
      <div class="rank-item"><span class="rank-num ${i < 3 ? "top" : ""}">${i + 1}</span>
      <span class="rank-name">${esc(r.avatar || "🧑")} ${esc(r.real_name || r.username)}</span>
      <span style="font-size:11px;color:var(--text-3)">${r.plays} 局</span>
      <span class="rank-score">${r.best}</span></div>`).join("")
      : `<div class="empty">暂无排行数据</div>`}</div>
  `;
};

/* ========== 智能复习 ========== */
Pages.review = async function () {
  const [due, stats] = await Promise.all([
    Api.get("/game/review/due").catch(() => ({ cards: [] })),
    Api.get("/game/review/stats").catch(() => ({})),
  ]);
  const cards = due.cards || [];
  return `
    <div class="stat-grid">
      <div class="stat-box"><div class="stat-box-num">${stats.total || 0}</div><div class="stat-box-label">生词总数</div></div>
      <div class="stat-box"><div class="stat-box-num" style="color:var(--warning)">${stats.due || 0}</div><div class="stat-box-label">今日待复习</div></div>
      <div class="stat-box"><div class="stat-box-num" style="color:var(--success)">${stats.mastered || 0}</div><div class="stat-box-label">已掌握</div></div>
      <div class="stat-box"><div class="stat-box-num">${stats.total ? Math.round((stats.mastered || 0) / stats.total * 100) : 0}%</div><div class="stat-box-label">掌握率</div></div>
    </div>
    <div class="section-title">今日复习任务（${cards.length}）</div>
    ${cards.length ? `<div class="card">${cards.map((c, i) => `
      <div class="word-card" id="reviewCard${i}">
        <div class="word-card-main">
          <div class="word-card-word">${esc(c.word)} <span class="word-card-phonetic">${esc(c.phonetic)}</span></div>
          <div class="word-card-meaning ${App.state.revealed === i ? "" : "hidden"}">${esc(c.meaning)}</div>
          <div class="mastery-dots">${[1,2,3,4,5].map(k => `<span class="mastery-dot ${k <= c.mastery ? "on" : ""}"></span>`).join("")}</div>
        </div>
        <button class="icon-btn" onclick="speak('${esc(c.word)}')">🔊</button>
      </div>
      <div style="display:flex;gap:8px;margin-bottom:14px">
        <button class="btn btn-ghost" style="flex:1" onclick="App.toggleMeaning(${i})">👁 显示释义</button>
        <button class="btn btn-success" style="flex:1" onclick="App.reviewCard(${c.id},true)">✅ 认识</button>
        <button class="btn btn-danger" style="flex:1" onclick="App.reviewCard(${c.id},false)">❌ 不认识</button>
      </div>`).join("")}</div>` : `<div class="card"><div class="empty"><span class="empty-icon">🎉</span>今日复习任务已全部完成！</div></div>`}
    <div class="result-block blue" style="font-size:12px">
      🧠 <b>艾宾浩斯记忆法：</b>新词在第 1、2、4、7、15 天安排复习，答「认识」提升掌握度并拉长间隔，
      答「不认识」则重置掌握度、次日再练。
    </div>
  `;
};

/* ========== 打卡 ========== */
Pages.checkin = async function () {
  const d = await Api.get("/gamify/checkin/status");
  const cal = d.calendar || [];
  const done = new Set(cal.map(c => c.checkin_date));
  const cells = [];
  const todayDate = new Date();
  const week = ["日", "一", "二", "三", "四", "五", "六"];
  week.forEach(w => cells.push(`<div class="calendar-head">${w}</div>`));
  const firstDay = new Date(todayDate.getFullYear(), todayDate.getMonth(), 1).getDay();
  for (let i = 0; i < firstDay; i++) cells.push("<div></div>");
  const daysInMonth = new Date(todayDate.getFullYear(), todayDate.getMonth() + 1, 0).getDate();
  for (let day = 1; day <= daysInMonth; day++) {
    const ds = `${todayDate.getFullYear()}-${String(todayDate.getMonth() + 1).padStart(2, "0")}-${String(day).padStart(2, "0")}`;
    cells.push(`<div class="calendar-cell ${done.has(ds) ? "done" : ""}" title="${ds}">${day}</div>`);
  }
  return `
    <div class="checkin-hero">
      <div class="checkin-streak">🔥 ${d.streak || 0}</div>
      <div class="checkin-days">连续打卡天数 · 累计 ${d.total_days || 0} 天</div>
    </div>
    <div class="card" style="text-align:center">
      <div style="font-size:14px;margin-bottom:12px">${d.checked_today ? "✅ 今日已完成打卡，继续保持！" : "今天还没有打卡哦"}</div>
      <button class="btn btn-primary btn-block" ${d.checked_today ? "disabled" : ""} onclick="App.doCheckin()">
        ${d.checked_today ? "今日已打卡" : "📅 立即打卡"}</button>
    </div>
    <div class="card">
      <div class="card-head"><div class="card-title">📆 ${todayDate.getMonth() + 1} 月打卡日历</div></div>
      <div class="calendar-grid">${cells.join("")}</div>
    </div>
    ${cal.length ? `<div class="section-title">最近记录</div><div class="card">${cal.slice(0, 10).map(c => `
      <div class="list-item" style="display:flex"><span>${esc(c.checkin_date)}</span>
      <span style="flex:1;text-align:right;color:var(--text-3);font-size:12px">${esc(c.activities)}</span>
      <b style="margin-left:12px">${c.minutes} 分钟</b></div>`).join("")}</div>` : ""}
  `;
};

/* ========== 错题本 ========== */
Pages.wrong = async function () {
  const types = await Api.get("/wrong/types");
  const type = App.state.wrongType || "";
  const d = await Api.get("/wrong/list" + (type ? "?question_type=" + encodeURIComponent(type) : ""));
  const qs = d.questions || [];
  return `
    <div class="chips"><button class="chip ${!type ? "active" : ""}" onclick="App.state.wrongType='';App.render()">全部</button>
      ${types.types.map(t => `<button class="chip ${t === type ? "active" : ""}" onclick="App.state.wrongType='${t}';App.render()">${t}</button>`).join("")}</div>
    <div class="card">
      <div class="card-head"><div class="card-title">共 ${qs.length} 道错题</div>
        <button class="btn btn-ghost btn-sm" onclick="App.openAddWrong()">＋ 手动添加</button></div>
      ${qs.length ? qs.map(q => `
        <div class="list-item">
          <div><span class="tag tag-blue">${esc(q.question_type)}</span><span style="font-size:11px;color:var(--text-3)">${esc(q.source_type)}</span></div>
          <div class="list-title" style="margin-top:6px">${esc(q.question)}</div>
          <div class="list-content">❌ 我的答案：${esc(q.my_answer) || "—"}</div>
          <div class="list-content" style="color:var(--success)">✅ 正确答案：${esc(q.correct_answer) || "—"}</div>
          <div class="list-meta" style="margin-top:6px">💡 ${esc(q.analysis)}</div>
          <div style="text-align:right;margin-top:6px"><button class="btn btn-danger btn-sm" onclick="App.deleteWrong(${q.id})">删除</button></div>
        </div>`).join("") : `<div class="empty"><span class="empty-icon">✅</span>没有错题，继续保持！</div>`}
    </div>`;
};

/* ========== 学习报告 ========== */
Pages.report = async function () {
  const [ov, daily] = await Promise.all([
    Api.get("/gamify/report/overview"), Api.get("/gamify/report/daily?days=7"),
  ]);
  const s = ov.stats;
  const maxM = Math.max(1, ...(daily.days || []).map(d => d.minutes));
  const bars = (daily.days || []).map(d => `
    <div class="chart-col"><div class="chart-value">${d.minutes || ""}</div>
      <div class="chart-bar" style="height:${Math.max(3, d.minutes / maxM * 100)}%"></div>
      <div class="chart-label">${esc(d.date.slice(5))}</div></div>`).join("");
  const colors = ["#4F46E5", "#06B6D4", "#10B981", "#F59E0B", "#EF4444", "#8B5CF6"];
  const totalWrong = (s.wrong_by_type || []).reduce((a, b) => a + b.value, 0) || 1;
  return `
    <div class="stat-grid">
      <div class="stat-box"><div class="stat-box-num">${s.study_days}</div><div class="stat-box-label">学习天数</div></div>
      <div class="stat-box"><div class="stat-box-num">${s.total_minutes}</div><div class="stat-box-label">学习分钟</div></div>
      <div class="stat-box"><div class="stat-box-num">${s.vocab_count}</div><div class="stat-box-label">生词收藏</div></div>
      <div class="stat-box"><div class="stat-box-num">${s.achievement_count}</div><div class="stat-box-label">获得成就</div></div>
      <div class="stat-box"><div class="stat-box-num">${s.chat_count}</div><div class="stat-box-label">口语练习</div></div>
      <div class="stat-box"><div class="stat-box-num">${s.essay_count}</div><div class="stat-box-label">作文批改</div></div>
      <div class="stat-box"><div class="stat-box-num">${s.avg_score}</div><div class="stat-box-label">作文均分</div></div>
      <div class="stat-box"><div class="stat-box-num">${s.wrong_count}</div><div class="stat-box-label">错题数量</div></div>
    </div>
    <div class="section-title">近 7 天学习时长（分钟）</div>
    <div class="card"><div class="chart-wrap">${bars}</div></div>
    <div class="section-title">错题类型分布</div>
    <div class="card">${(s.wrong_by_type || []).length ? `
      <div style="display:flex;height:16px;border-radius:8px;overflow:hidden">
        ${s.wrong_by_type.map((x, i) => `<div style="width:${x.value / totalWrong * 100}%;background:${colors[i % colors.length]}"></div>`).join("")}
      </div>
      <div class="donut-legend">${s.wrong_by_type.map((x, i) => `<span class="legend-item">
        <span class="legend-dot" style="background:${colors[i % colors.length]}"></span>${esc(x.name)} ${x.value}</span>`).join("")}</div>`
      : `<div class="empty">暂无错题数据</div>`}</div>
    <div class="section-title">成就徽章</div>
    <div class="card"><div class="achieve-grid" id="achieveGrid"><div class="empty">加载中...</div></div></div>
  `;
};

/* ========== 个人中心 ========== */
Pages.profile = async function () {
  const u = App.user;
  const ach = await Api.get("/gamify/achievements").catch(() => ({ list: [] }));
  return `
    <div class="card" style="text-align:center">
      <div style="font-size:56px">${esc(u.avatar || "🧑‍🎓")}</div>
      <div style="font-size:18px;font-weight:700;margin-top:8px">${esc(u.real_name || u.username)}</div>
      <div style="color:var(--text-3);font-size:12px">@${esc(u.username)} · ${esc(u.role === "student" ? "学生" : u.role === "teacher" ? "教师" : "管理员")}</div>
      <div style="margin-top:8px"><span class="tag tag-blue">${esc(u.grade || "未填写班级")}</span>
        <span class="tag tag-green">${esc(u.english_level || "未填写水平")}</span></div>
    </div>
    <div class="card">
      <div class="card-head"><div class="card-title">🏅 我的成就（${ach.list.filter(a => a.unlocked).length}/${ach.list.length}）</div></div>
      <div class="achieve-grid">${ach.list.map(a => `
        <div class="achieve-item ${a.unlocked ? "unlocked" : ""}">
          <div class="achieve-icon">${esc(a.icon)}</div>
          <div class="achieve-name">${esc(a.name)}</div>
          <div class="achieve-desc">${esc(a.description)}</div>
        </div>`).join("")}</div>
    </div>
    <div class="card">
      <div class="list-item" onclick="App.openEditProfile()" style="cursor:pointer">✏️ 编辑个人资料 <span style="float:right;color:var(--text-3)">›</span></div>
      <div class="list-item" onclick="App.openServerSetting()" style="cursor:pointer">⚙️ 服务器设置 <span style="float:right;color:var(--text-3)">${esc(Config.server || "同源")} ›</span></div>
      <div class="list-item" onclick="App.navigate('report')" style="cursor:pointer">📊 查看学习报告 <span style="float:right;color:var(--text-3)">›</span></div>
    </div>
    <button class="btn btn-danger btn-block" onclick="App.logout()">退出登录</button>
  `;
};

/* ========== 教师工作台（子导航） ========== */
const TEACHER_TABS = [
  { id: "overview", label: "📊 班级总览" },
  { id: "students", label: "👥 学生画像" },
  { id: "wrongs", label: "❌ 错题归因" },
  { id: "alerts", label: "🚨 学情预警" },
];
const ADMIN_TABS = [
  { id: "overview", label: "📊 系统总览" },
  { id: "users", label: "👥 用户管理" },
  { id: "audit", label: "🔍 内容审计" },
  { id: "logs", label: "📜 系统日志" },
  { id: "health", label: "💚 系统健康" },
];
const subTabsHtml = (tabs, active) => `<div class="sub-tabs">${tabs.map(t =>
  `<button class="sub-tab ${t.id === active ? "active" : ""}" onclick="App.switchTab('${t.id}')">${t.label}</button>`).join("")}</div>`;

Pages.teacher = async function () {
  const tab = App.state.teacherTab || "overview";
  let body = "";
  if (tab === "overview") body = await teacherOverview();
  else if (tab === "students") body = await teacherStudents();
  else if (tab === "wrongs") body = await teacherWrongs();
  else if (tab === "alerts") body = await teacherAlerts();
  return subTabsHtml(TEACHER_TABS, tab) + body;
};

async function teacherOverview() {
  const d = await Api.get("/system/teacher/overview");
  const s = d.summary;
  const kpis = [
    ["indigo", s.students, "班级学生"],
    ["teal", s.essays, "作文批改"],
    ["amber", s.avg_score, "作文均分"],
    ["rose", s.wrongs, "累计错题"],
    ["violet", s.conversations, "口语对话"],
    ["sky", s.vocab, "生词卡片"],
  ];
  const maxTrend = Math.max(1, ...d.trend.map(t => t.words + t.essays + t.practices + t.conversations));
  const trendHtml = d.trend.map(t => {
    const v = t.words + t.essays + t.practices + t.conversations;
    return `<div class="chart-col"><div class="chart-value">${v || ""}</div>
      <div class="chart-bar" style="height:${Math.max(3, v / maxTrend * 130)}px"></div>
      <div class="chart-label">${esc(t.date)}</div></div>`;
  }).join("");
  const barHtml = (rows, color) => {
    const max = Math.max(1, ...rows.map(r => r.value));
    return rows.length ? rows.slice(0, 6).map(r => `<div class="bar-row">
      <span class="bar-name">${esc(r.name)}</span>
      <div class="bar-track"><div class="bar-fill" style="width:${r.value / max * 100}%;${color ? "background:" + color : ""}"></div></div>
      <span class="bar-val">${r.value}</span></div>`).join("") : `<div class="empty">暂无数据</div>`;
  };
  return `
    <div class="kpi-grid">${kpis.map(k => `<div class="kpi kpi-${k[0]}"><div class="kpi-num">${k[1]}</div><div class="kpi-label">${k[2]}</div></div>`).join("")}</div>
    <div class="section-title">近 7 天学习活跃度</div>
    <div class="card"><div class="chart-wrap">${trendHtml}</div>
      <div style="font-size:12px;color:var(--text-3);text-align:center">按每日 词/作文/训练/口语 活动总量统计</div></div>
    <div class="two-col">
      <div class="card"><div class="card-title">🎯 班级薄弱题型</div>${barHtml(d.wrong_by_type, "linear-gradient(90deg,#F43F5E,#FB7185)")}</div>
      <div class="card"><div class="card-title">📚 错题来源分布</div>${barHtml(d.wrong_by_source, "linear-gradient(90deg,#F59E0B,#FBBF24)")}</div>
    </div>
    <div class="card"><div class="card-title">⭐ 学习活跃之星</div>
      ${d.stars.length ? d.stars.map((x, i) => `<div class="list-item" style="display:flex;align-items:center;gap:10px">
        <span style="font-size:20px">${i === 0 ? "🥇" : i === 1 ? "🥈" : i === 2 ? "🥉" : "🌟"}</span>
        <div style="flex:1"><div class="list-title">${esc(x.real_name || x.username)}</div>
          <div class="list-meta">活跃 ${x.active_days} 天 · 学习 ${x.minutes} 分钟</div></div>
        <span class="tag tag-blue">${x.minutes}′</span></div>`).join("") : `<div class="empty">暂无学习数据</div>`}
    </div>`;
}

async function teacherStudents() {
  const d = await Api.get("/system/teacher/students");
  const levelTag = { good: ['tag-green', '良好'], warning: ['tag-amber', '关注'], danger: ['tag-red', '预警'] };
  return `<div class="card"><div class="card-head"><div class="card-title">👥 学生画像列表（${d.students.length}）</div></div>
    <div style="font-size:12px;color:var(--text-3);margin-bottom:10px">点击学生查看完整学习档案（错题 / 作文 / 口语 / 生词）</div>
    ${d.students.length ? d.students.map(s => {
      const lt = levelTag[s.level] || levelTag.warning;
      return `<div class="list-item" onclick="App.openStudentDetail(${s.student.id})" style="cursor:pointer">
        <div class="list-title">${esc(s.student.real_name || s.student.username)} <span class="tag ${lt[0]}">${lt[1]}</span>
          ${s.weak_type ? `<span class="tag tag-gray">薄弱：${esc(s.weak_type)}</span>` : ""}</div>
        <div class="list-meta">作文 ${s.essays} 篇（均分 ${s.avg_score}）· 口语 ${s.conversations} · 错题 ${s.wrongs} · 生词 ${s.vocab}</div>
        <div class="list-meta">近 7 天学习 ${s.recent_days} 天 / ${s.recent_minutes} 分钟 · 活跃分 ${s.activity}</div>
      </div>`;
    }).join("") : `<div class="empty">暂无学生数据</div>`}
  </div>`;
}

async function teacherWrongs() {
  const d = await Api.get("/system/teacher/wrong-analysis");
  const barHtml = (rows) => {
    const max = Math.max(1, ...rows.map(r => r.value !== undefined ? r.value : r.cnt));
    return rows.length ? rows.slice(0, 8).map(r => `<div class="bar-row">
      <span class="bar-name">${esc(r.name || (r.real_name || r.username) || String(r.question).slice(0, 8))}</span>
      <div class="bar-track"><div class="bar-fill" style="width:${(r.value !== undefined ? r.value : r.cnt) / max * 100}%"></div></div>
      <span class="bar-val">${r.value !== undefined ? r.value : r.cnt}</span></div>`).join("") : `<div class="empty">暂无数据</div>`;
  };
  return `
    <div class="two-col">
      <div class="card"><div class="card-title">📂 错题题型分布</div>${barHtml(d.by_type)}</div>
      <div class="card"><div class="card-title">🔗 错题来源分布</div>${barHtml(d.by_source)}</div>
    </div>
    <div class="card"><div class="card-title">🔥 班级高频错题 TOP</div>
      ${d.hot.length ? d.hot.map((h, i) => `<div class="qa-block">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px">
          <span class="tag tag-red">${i + 1} · ${h.cnt} 人错</span><span class="tag tag-gray">${esc(h.question_type)}</span></div>
        <div class="qa-text"><b>${esc(h.question)}</b></div>
        <div class="qa-text qa-right" style="margin-top:6px">✅ 正确答案：${esc(h.correct_answer)}</div>
        ${h.students && h.students.length ? `<div class="qa-label" style="margin-top:8px">出错学生：${h.students.map(esc).join("、")}</div>` : ""}
      </div>`).join("") : `<div class="empty">暂无错题数据</div>`}
    </div>
    <div class="card"><div class="card-title">🔁 反复出错（需重点讲评）</div>
      ${d.repeated.length ? d.repeated.map(r => `<div class="list-item">
        <div class="list-title">${esc(r.real_name || r.username)} <span class="tag tag-red">错 ${r.cnt} 次</span></div>
        <div class="list-meta">${esc(String(r.question).slice(0, 70))}</div></div>`).join("") : `<div class="empty">暂无重复错题</div>`}
    </div>
    <div class="card"><div class="card-title">📈 学生错题量排名</div>${barHtml(d.by_student)}</div>`;
}

async function teacherAlerts() {
  const d = await Api.get("/system/teacher/alerts");
  return `<div class="two-col" style="grid-template-columns:1fr 1fr">
    <div class="kpi kpi-rose"><div class="kpi-num">${d.danger_count}</div><div class="kpi-label">🔴 重点预警</div></div>
    <div class="kpi kpi-amber"><div class="kpi-num">${d.warning_count}</div><div class="kpi-label">🟡 需要关注</div></div>
  </div>
  <div class="section-title">预警学生清单（含具体原因与建议）</div>
  ${d.alerts.length ? d.alerts.map(a => `<div class="alert-card ${a.level}">
    <div style="display:flex;justify-content:space-between;align-items:center">
      <div class="list-title">${esc(a.student.real_name || a.student.username)} <span class="tag tag-gray">${esc(a.student.grade)}</span></div>
      <span class="tag ${a.level === 'danger' ? 'tag-red' : 'tag-amber'}">${a.level === 'danger' ? '重点预警' : '需关注'}</span></div>
    ${a.reasons.map(r => `<div class="alert-reason">• ${esc(r)}</div>`).join("")}
    <div class="alert-suggest">💡 ${esc(a.suggestion)}</div>
    <button class="btn btn-ghost btn-sm" style="margin-top:8px" onclick="App.openStudentDetail(${a.student.id})">查看学习档案 ›</button>
  </div>`).join("") : `<div class="card"><div class="empty">🎉 全班学习状态良好，暂无预警</div></div>`}`;
}

/* ========== 管理控制台（子导航） ========== */
Pages.admin = async function () {
  const tab = App.state.adminTab || "overview";
  let body = "";
  if (tab === "overview") body = await adminOverview();
  else if (tab === "users") body = await adminUsers();
  else if (tab === "audit") body = await adminAudit();
  else if (tab === "logs") body = await adminLogs();
  else if (tab === "health") body = await adminHealth();
  return subTabsHtml(ADMIN_TABS, tab) + body;
};

async function adminOverview() {
  const d = await Api.get("/system/admin/overview");
  const s = d.summary;
  const kpis = [
    ["indigo", s.users, "注册用户"], ["teal", s.new_today, "今日新增"],
    ["amber", s.total_content, "内容总量"], ["violet", s.total_actions, "操作记录"],
  ];
  const maxTrend = Math.max(1, ...d.trend.map(t => t.new_users + t.actions));
  const trendHtml = d.trend.map(t => {
    const v = t.new_users + t.actions;
    return `<div class="chart-col"><div class="chart-value">${v || ""}</div>
      <div class="chart-bar" style="height:${Math.max(3, v / maxTrend * 130)}px"></div>
      <div class="chart-label">${esc(t.date)}</div></div>`;
  }).join("");
  const roleMax = Math.max(1, ...d.role_dist.map(r => r.value));
  const roleHtml = d.role_dist.map(r => `<div class="bar-row">
    <span class="bar-name">${esc(r.name)}</span>
    <div class="bar-track"><div class="bar-fill" style="width:${r.value / roleMax * 100}%"></div></div>
    <span class="bar-val">${r.value}</span></div>`).join("");
  const moduleRows = Object.entries(d.table_counts).map(([k, v]) => `<div class="list-item" style="display:flex">
    <div style="flex:1"><div class="list-title" style="font-size:13px">${esc(k)}</div></div>
    <span class="tag tag-blue">${v}</span></div>`).join("");
  return `
    <div class="kpi-grid">${kpis.map(k => `<div class="kpi kpi-${k[0]}"><div class="kpi-num">${k[1]}</div><div class="kpi-label">${k[2]}</div></div>`).join("")}</div>
    <div class="two-col">
      <div class="card"><div class="card-title">👤 用户角色分布</div>${roleHtml}</div>
      <div class="card"><div class="card-title">📈 近 7 日系统活跃</div><div class="chart-wrap">${trendHtml}</div></div>
    </div>
    <div class="card"><div class="card-title">🗄️ 数据表记录数</div>${moduleRows}</div>`;
}

async function adminUsers() {
  const d = await Api.get("/system/admin/users");
  const roleTag = { student: 'tag-blue', teacher: 'tag-green', admin: 'tag-violet' };
  return `<div class="card"><div class="card-head"><div class="card-title">👥 用户管理（${d.users.length}）</div>
      <button class="btn btn-ghost btn-sm" onclick="App.openCreateUser()">＋ 新增</button></div>
    <div class="form-row" style="margin-bottom:12px"><input id="userSearch" placeholder="🔍 搜索用户名 / 姓名 / 班级" oninput="App.filterUsers()"></div>
    <div id="userList">${userListHtml(d.users)}</div>
  </div>`;
}

function userListHtml(users) {
  const roleTag = { student: 'tag-blue', teacher: 'tag-green', admin: 'tag-violet' };
  if (!users.length) return `<div class="empty">没有匹配的用户</div>`;
  return users.map(u => `<div class="list-item" style="display:flex;align-items:center">
    <div style="flex:1"><div class="list-title">${esc(u.real_name || u.username)} <span class="tag ${roleTag[u.role] || 'tag-gray'}">${esc(u.role)}</span></div>
      <div class="list-meta">@${esc(u.username)} · ${esc(u.grade || "无班级")} · ${esc(u.create_time || "")}</div></div>
    <div style="display:flex;flex-direction:column;gap:5px">
      <button class="btn btn-ghost btn-sm" onclick="App.openResetPwd(${u.id},'${esc(u.username)}')">重置密码</button>
      ${u.id !== App.user.id ? `<button class="btn btn-danger btn-sm" onclick="App.deleteUser(${u.id})">删除</button>` : ""}
    </div>
  </div>`).join("");
}

async function adminAudit() {
  const d = await Api.get("/system/admin/content-audit");
  const cv = d.content_volume, q = d.quality;
  const kpis = [
    ["indigo", cv.essays, "作文"], ["teal", cv.speech, "口语消息"],
    ["amber", cv.wrongs, "错题"], ["rose", cv.vocab, "生词"],
  ];
  const maxUser = Math.max(1, ...d.active_users.map(u => u.minutes));
  const userHtml = d.active_users.map(u => `<div class="bar-row">
    <span class="bar-name">${esc(u.real_name || u.username)}</span>
    <div class="bar-track"><div class="bar-fill" style="width:${u.minutes / maxUser * 100}%"></div></div>
    <span class="bar-val">${u.minutes}′</span></div>`).join("");
  const maxAct = Math.max(1, ...d.action_dist.map(a => a.value));
  const actHtml = d.action_dist.length ? d.action_dist.map(a => `<div class="bar-row">
    <span class="bar-name">${esc(a.name)}</span>
    <div class="bar-track"><div class="bar-fill" style="width:${a.value / maxAct * 100}%;background:linear-gradient(90deg,#14B8A6,#0D9488)"></div></div>
    <span class="bar-val">${a.value}</span></div>`).join("") : `<div class="empty">暂无日志</div>`;
  return `
    <div class="kpi-grid">${kpis.map(k => `<div class="kpi kpi-${k[0]}"><div class="kpi-num">${k[1]}</div><div class="kpi-label">${k[2]}</div></div>`).join("")}</div>
    <div class="card"><div class="card-title">✨ 内容质量指标</div>
      <div class="stat-grid">
        <div class="stat-box"><div class="stat-box-num">${q.essay_avg}</div><div class="stat-box-label">作文平均分</div></div>
        <div class="stat-box"><div class="stat-box-num">${q.essay_max}</div><div class="stat-box-label">作文最高分</div></div>
        <div class="stat-box"><div class="stat-box-num">${q.wrong_types}</div><div class="stat-box-label">错题题型数</div></div>
        <div class="stat-box"><div class="stat-box-num">${q.mastered_words}</div><div class="stat-box-label">已掌握单词</div></div>
        <div class="stat-box"><div class="stat-box-num">${cv.checkins}</div><div class="stat-box-label">打卡记录</div></div>
        <div class="stat-box"><div class="stat-box-num">${q.achievements}</div><div class="stat-box-label">成就解锁</div></div>
      </div></div>
    <div class="two-col">
      <div class="card"><div class="card-title">🏆 活跃用户 TOP</div>${userHtml || '<div class="empty">暂无数据</div>'}</div>
      <div class="card"><div class="card-title">📜 行为类型统计</div>${actHtml}</div>
    </div>`;
}

async function adminLogs() {
  const d = await Api.get("/system/admin/logs");
  return `<div class="card"><div class="card-head"><div class="card-title">📜 系统日志（最近 ${Math.min(d.logs.length, 100)} 条）</div></div>
    <div class="form-row" style="margin-bottom:12px"><input id="logSearch" placeholder="🔍 筛选行为 / 详情" oninput="App.filterLogs()"></div>
    <div id="logList">${logListHtml(d.logs.slice(0, 100))}</div></div>`;
}

function logListHtml(logs) {
  if (!logs.length) return `<div class="empty">没有匹配的日志</div>`;
  return logs.map(l => `<div class="list-item">
    <div class="list-title">${esc(l.action)} <span class="tag tag-gray">@${esc(l.username || "system")}</span></div>
    <div class="list-meta">${esc(l.detail)} · ${esc(l.create_time)}</div></div>`).join("");
}

async function adminHealth() {
  const d = await Api.get("/system/admin/health");
  const ok = d.status === "healthy";
  const rows = Object.entries(d.table_counts).map(([k, v]) => `<div class="list-item" style="display:flex">
    <div style="flex:1"><div class="list-title" style="font-size:13px">${esc(k)}</div></div>
    <span class="tag ${v < 0 ? 'tag-red' : 'tag-gray'}">${v < 0 ? '异常' : v + ' 条'}</span></div>`).join("");
  return `<div class="card" style="text-align:center">
      <div style="font-size:44px">${ok ? "💚" : "⚠️"}</div>
      <div style="font-size:18px;font-weight:700;margin:8px 0">系统运行${ok ? "正常" : "异常"}</div>
      <div class="${ok ? 'health-ok' : 'health-warn'}">完整性检查：${esc(d.integrity)}</div>
    </div>
    <div class="card"><div class="card-title">🖥️ 运行环境</div>
      <div class="list-item"><div class="list-title">数据库</div><div class="list-meta">${esc(d.db_path)} · ${d.db_size_kb} KB</div></div>
      <div class="list-item"><div class="list-title">Python</div><div class="list-meta">${esc(d.python)}</div></div>
    </div>
    <div class="card"><div class="card-title">🗄️ 数据表状态（${Object.keys(d.table_counts).length} 张表）</div>${rows}</div>`;
}

/* ---------------- App 主控制器 ---------------- */
const App = {
  user: null,
  page: "home",
  state: {},
  recognition: null,

  async init() {
    setTimeout(() => $("splash").classList.add("hidden"), 700);
    this.bindAuth();
    this.renderNav();
    if (Api.token) {
      try {
        const d = await Api.get("/user/me");
        this.user = d.user;
      } catch (e) { Api.token = ""; localStorage.removeItem("yingban_token"); }
    }
    this.user ? this.showApp() : this.showAuth();
  },

  bindAuth() {
    document.querySelectorAll(".auth-tab").forEach(btn => {
      btn.onclick = () => {
        document.querySelectorAll(".auth-tab").forEach(b => b.classList.remove("active"));
        btn.classList.add("active");
        const reg = btn.dataset.tab === "register";
        $("loginForm").classList.toggle("hidden", reg);
        $("registerForm").classList.toggle("hidden", !reg);
      };
    });
    $("loginForm").onsubmit = async (e) => {
      e.preventDefault();
      try {
        const d = await Api.post("/user/login", {
          username: $("loginUser").value.trim(), password: $("loginPwd").value,
        });
        Api.token = d.token;
        localStorage.setItem("yingban_token", d.token);
        this.user = d.user;
        this.showApp();
        // 登录后自动每日打卡
        const ck = await Api.post("/gamify/checkin", { minutes: 1, activities: "登录学习" }).catch(() => null);
        if (ck && ck.new_achievements && ck.new_achievements.length) showAchievements(ck.new_achievements);
      } catch (err) { $("loginError").textContent = err.message; }
    };
    $("registerForm").onsubmit = async (e) => {
      e.preventDefault();
      try {
        const d = await Api.post("/user/register", {
          username: $("regUser").value.trim(), password: $("regPwd").value,
          real_name: $("regName").value.trim(), grade: $("regGrade").value.trim(),
          english_level: $("regLevel").value,
        });
        toast(d.message, "success");
        document.querySelector('[data-tab="login"]').click();
      } catch (err) { $("regError").textContent = err.message; }
    };
  },

  showAuth() {
    $("authView").classList.remove("hidden");
    $("appView").classList.add("hidden");
  },

  showApp() {
    $("authView").classList.add("hidden");
    $("appView").classList.remove("hidden");
    $("avatarBtn").textContent = this.user.avatar || "🧑‍🎓";
    // 先清除上次登录可能残留的动态菜单，避免重复累积
    for (let i = NAV.length - 1; i >= 0; i--) {
      if (NAV[i].id === "teacher" || NAV[i].id === "admin") NAV.splice(i, 1);
    }
    // 教师/管理员菜单
    if (this.user.role === "teacher") NAV.push({ id: "teacher", label: "教师工作台", icon: "👩‍🏫", group: "管理" });
    if (this.user.role === "admin") NAV.push({ id: "admin", label: "管理控制台", icon: "🛠️", group: "管理" });
    this.renderNav();
    this.refreshStreak();
    this.navigate("home");
  },

  async logout(silent = false) {
    await Api.post("/user/logout").catch(() => {});
    Api.token = "";
    localStorage.removeItem("yingban_token");
    this.user = null;
    this.state = {};
    this.showAuth();
    if (!silent) toast("已退出登录");
  },

  renderNav() {
    const tabs = NAV.filter(n => n.tab);
    $("tabbar").innerHTML = tabs.map(n => `
      <button class="tab-item ${n.id === this.page ? "active" : ""}" onclick="App.navigate('${n.id}')">
        <span class="tab-icon">${n.icon}</span><span>${n.label.replace("AI ", "")}</span>
      </button>`).join("");
    let html = "", lastGroup = "";
    NAV.forEach(n => {
      if (n.group !== lastGroup) { html += `<div class="nav-group">${n.group}</div>`; lastGroup = n.group; }
      html += `<button class="nav-item ${n.id === this.page ? "active" : ""}" onclick="App.navigate('${n.id}')">
        <span class="nav-icon">${n.icon}</span>${n.label}</button>`;
    });
    $("sideNav").innerHTML = html;
  },

  toggleSidebar() { $("sidebar").classList.toggle("open"); },

  async refreshStreak() {
    try {
      const d = await Api.get("/gamify/checkin/status");
      $("streakPill").innerHTML = `🔥 <span>${d.streak || 0}</span>`;
    } catch (e) { /* ignore */ }
  },

  async navigate(page) {
    this.page = page;
    const meta = PAGE_META[page] || [page, ""];
    $("pageTitle").textContent = meta[0];
    $("pageSubtitle").textContent = meta[1];
    this.renderNav();
    $("sidebar").classList.remove("open");
    await this.render();
    window.scrollTo(0, 0);
  },

  async render() {
    const el = $("pageContent");
    el.innerHTML = `<div class="empty">加载中...</div>`;
    try {
      const fn = Pages[this.page] || Pages.home;
      el.innerHTML = await fn();
      this.afterRender();
    } catch (err) {
      el.innerHTML = `<div class="card"><div class="empty">😕 ${esc(err.message)}
        <br><br><button class="btn btn-primary btn-sm" onclick="App.render()">重试</button></div></div>`;
    }
  },

  afterRender() {
    // 作文历史异步填充
    if (this.page === "essay") this.loadEssayHistory();
    // 学习报告成就异步填充
    if (this.page === "report") this.loadReportAchievements();
    // 词库查询结果回填
    if (this.page === "vision" && this.state.searchResult) {
      $("wordSearchResult").innerHTML = this.state.searchResult;
    }
  },

  /* ---------- 口语 ---------- */
  setScene(s) { this.state.scene = s; this.state.chat = []; this.state.cid = null; this.render(); },
  newChat() { this.state.chat = []; this.state.cid = null; this.render(); toast("已开启新会话"); },
  async sendChat() {
    const input = $("chatInput");
    const msg = input.value.trim();
    if (!msg) return;
    input.value = "";
    this.state.chat.push({ role: "user", content: msg });
    this.state.chat.push({ role: "ai", content: "思考中..." });
    this.renderChatArea();
    try {
      const d = await Api.post("/speech/chat", {
        conversation_id: this.state.cid || null, scene: this.state.scene || "日常对话", message: msg,
      });
      this.state.cid = d.conversation_id;
      this.state.chat[this.state.chat.length - 1] = {
        role: "ai", content: d.reply, feedback: d.feedback,
      };
      this.renderChatArea();
      if (d.new_achievements && d.new_achievements.length) showAchievements(d.new_achievements);
      this.refreshStreak();
    } catch (err) {
      this.state.chat.pop();
      toast(err.message, "error");
      this.renderChatArea();
    }
  },
  renderChatArea() {
    const box = $("chatBox");
    if (!box) return;
    box.innerHTML = this.state.chat.map(m => `
      <div class="msg ${m.role}"><div>${nl2br(m.content)}</div>
        ${m.feedback ? `<div class="feedback">💡 ${nl2br(m.feedback)}</div>` : ""}
        ${m.role === "ai" && m.content !== "思考中..." ? `<div class="msg-actions">
          <button class="btn btn-ghost btn-sm" onclick="speak(this.dataset.text)" data-text="${esc(m.content)}">🔊 朗读</button></div>` : ""}
      </div>`).join("");
    box.scrollTop = box.scrollHeight;
  },
  async chatHistory() {
    const d = await Api.get("/speech/conversations");
    this.openModal("历史会话", d.conversations.length ? d.conversations.map(c => `
      <div class="list-item" onclick="App.openConversation(${c.id})" style="cursor:pointer">
        <div class="list-title">🎙️ ${esc(c.title)}</div><div class="list-meta">${esc(c.scene)} · ${esc(c.create_time)}</div>
      </div>`).join("") : `<div class="empty">暂无历史会话</div>`);
  },
  async openConversation(id) {
    const d = await Api.get("/speech/messages/" + id);
    this.closeModal();
    this.state.cid = id;
    this.state.scene = d.conversation.scene;
    this.state.chat = d.messages.map(m => ({ role: m.role, content: m.content, feedback: m.feedback }));
    await this.render();
  },
  toggleMic() {
    const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
    const btn = $("micBtn");
    if (!SR) { toast("当前设备不支持语音输入，请使用键盘"); return; }
    if (this.recognition) {
      this.recognition.stop(); this.recognition = null;
      btn.classList.remove("active"); btn.textContent = "🎤";
      return;
    }
    const r = new SR();
    r.lang = "en-US"; r.interimResults = false; r.maxAlternatives = 1;
    r.onresult = (e) => {
      const text = e.results[0][0].transcript;
      $("chatInput").value = text;
      toast("已识别：" + text, "success");
    };
    r.onerror = () => toast("语音识别失败，请重试", "error");
    r.onend = () => { this.recognition = null; btn.classList.remove("active"); btn.textContent = "🎤"; };
    try { r.start(); this.recognition = r; btn.classList.add("active"); btn.textContent = "⏹"; toast("正在聆听，请说英文..."); }
    catch (e) { toast("无法启动麦克风"); }
  },

  /* ---------- 作文 ---------- */
  async submitEssay() {
    const content = $("essayContent").value.trim();
    if (content.length < 10) { toast("作文内容至少需要 10 个字符", "error"); return; }
    this.state.essayText = content;
    toast("AI 正在批改，请稍候...");
    try {
      const d = await Api.post("/essay/review", { essay_type: this.state.essayType || "议论文", content });
      this.state.essayResult = d;
      this.state.essayText = "";
      await this.render();
      toast("批改完成！", "success");
      if (d.new_achievements && d.new_achievements.length) showAchievements(d.new_achievements);
    } catch (err) { toast(err.message, "error"); }
  },
  async loadEssayHistory() {
    try {
      const d = await Api.get("/essay/history");
      const el = $("essayHistory");
      if (!el) return;
      el.innerHTML = d.essays.length ? d.essays.slice(0, 20).map(e => `
        <div class="list-item" style="display:flex;align-items:center">
          <div style="flex:1"><div class="list-title"><span class="tag tag-blue">${esc(e.essay_type)}</span> ${e.score} 分</div>
          <div class="list-meta">${esc(e.create_time)}</div></div>
          <button class="btn btn-ghost btn-sm" onclick="App.viewEssay(${e.id})">查看</button>
        </div>`).join("") : `<div class="empty">暂无批改记录</div>`;
    } catch (e) { /* ignore */ }
  },
  async viewEssay(id) {
    const d = await Api.get("/essay/" + id);
    this.openModal("作文详情", `<div style="font-size:13px;line-height:1.8;white-space:pre-wrap">${esc(d.essay.content)}</div>
      <div class="result-block blue" style="margin-top:12px"><h4>得分：${d.essay.score}</h4><p>${nl2br(d.essay.ai_comment)}</p></div>
      <div class="result-block green"><h4>润色版</h4><p>${nl2br(d.essay.ai_result)}</p></div>`);
  },

  /* ---------- 训练 ---------- */
  selectOption(i, j) { App.state.readingSel = App.state.readingSel || {}; App.state.readingSel[i] = j; },
  async submitPractice(type) {
    const val = $("practiceInput").value.trim();
    if (!val) { toast("请先作答", "error"); return; }
    const correct = type === "word" ? this.state.wordAnswer : this.state.translateAnswer;
    const ok = val.toLowerCase() === String(correct).toLowerCase();
    try {
      await Api.post("/practice/submit", {
        practice_type: type, question: this.state.wordQuestion || this.state.translateQuestion || "",
        user_answer: val, correct: correct, analysis: ok ? "回答正确！" : "请对照正确答案复习，本题已加入错题本。",
      });
    } catch (e) { /* ignore */ }
    $("practiceFeedback").innerHTML = `<div class="result-block ${ok ? "green" : "amber"}" style="margin-top:14px">
      <h4>${ok ? "✅ 回答正确！" : "❌ 回答有误"}</h4>
      <p>正确答案：${esc(correct)}${ok ? "" : "<br>本题已自动加入错题本"}</p></div>
      <button class="btn btn-primary btn-block" onclick="App.render()">下一题</button>`;
    this.refreshStreak();
  },
  async submitReading() {
    const ans = this.state.readingAnswers || [];
    const sel = this.state.readingSel || {};
    let ok = 0;
    ans.forEach((a, i) => { if (sel[i] === a) ok++; });
    await Api.post("/practice/submit", {
      practice_type: "reading", question: this.state.readingText || "阅读理解",
      user_answer: JSON.stringify(sel), correct: JSON.stringify(ans),
      analysis: `答对 ${ok}/${ans.length} 题`,
    }).catch(() => {});
    $("practiceFeedback").innerHTML = `<div class="result-block blue" style="margin-top:14px">
      <h4>答题完成</h4><p>答对 ${ok} / ${ans.length} 题${ok < ans.length ? "，错题已加入错题本" : "，全部正确！"}</p></div>
      <button class="btn btn-primary btn-block" onclick="App.render()">换一篇</button>`;
  },

  /* ---------- 背单词 ---------- */
  async switchLearnLevel(level) {
    this.state.learnLevel = level;
    this.state.learnCards = [];
    this.state.learnIdx = 0;
    this.state.learnRevealed = false;
    await this.render();
  },
  async loadLearnCards(onlyUnfamiliar) {
    try {
      const d = await Api.post("/learn/batch", {
        level: this.state.learnLevel || "intermediate",
        size: 10,
        only_unfamiliar: !!onlyUnfamiliar,
      });
      this.state.learnCards = d.cards || [];
      this.state.learnIdx = 0;
      this.state.learnRevealed = false;
      if (!this.state.learnCards.length) toast("该分类暂无单词", "");
      await this.render();
    } catch (err) { toast(err.message, "error"); }
  },
  async toggleLearnReveal() {
    this.state.learnRevealed = !this.state.learnRevealed;
    await this.render();
  },
  async markLearn(familiar) {
    const card = (this.state.learnCards || [])[this.state.learnIdx || 0];
    if (!card) return;
    try {
      await Api.post("/learn/mark", { word: card.word, familiar });
      card.familiar = familiar ? 1 : 0;
      toast(familiar ? "已标记为认识" : "已标记为待巩固", "success");
      const next = (this.state.learnIdx || 0) + 1;
      if (next >= this.state.learnCards.length) {
        this.state.learnCards = [];
        this.state.learnIdx = 0;
        toast("本组背诵完成！", "success");
      } else {
        this.state.learnIdx = next;
      }
      this.state.learnRevealed = false;
      await this.render();
    } catch (err) { toast(err.message, "error"); }
  },
  async favoriteLearnWord() {
    const card = (this.state.learnCards || [])[this.state.learnIdx || 0];
    if (!card) return;
    try {
      const d = await Api.post("/learn/add-to-vocab", { word: card.word });
      toast(d.message, "success");
      this.refreshStreak();
    } catch (err) { toast(err.message, "error"); }
  },

  /* ---------- 识图背单词 ---------- */
  // 用本地 Tesseract.js 识别图片中的英文（离线可用，不依赖公网）
  async runOCR(file) {
    if (typeof Tesseract === "undefined") throw new Error("OCR 引擎未加载");
    const base = "static/vendor/tesseract/";
    const worker = await Tesseract.createWorker("eng", 1, {
      workerPath: base + "worker.min.js",
      langPath: base + "langdata",
      corePath: base + "tesseract-core-simd-lstm.wasm.js",
      gzip: true,
      logger: (m) => {
        if (m.status === "recognizing text") {
          const pct = Math.round((m.progress || 0) * 100);
          const bar = $("ocrProgress");
          if (bar) bar.textContent = `正在识别文字… ${pct}%`;
        } else if (m.status && m.status.indexOf("loading") === 0) {
          const bar = $("ocrProgress");
          if (bar) bar.textContent = "正在加载识别引擎…";
        }
      },
    });
    try {
      const { data } = await worker.recognize(file);
      return (data && data.text ? data.text : "").trim();
    } finally {
      await worker.terminate();
    }
  },
  async handleImage(e) {
    const file = e.target.files[0];
    if (!file) return;
    toast("图片已选择，正在上传...");
    try {
      const d = await Api.upload(file);
      this.state.imageUrl = d.url;
      const imgUrl = Config.server + d.url;
      $("imagePreview").innerHTML = `<img class="preview-img" src="${imgUrl}" alt="预览" style="margin-top:12px" />
        <div id="ocrProgress" class="ocr-progress">正在准备识别引擎…</div>`;
      // 自动 OCR：本地 Tesseract.js 识别英文；失败降级为手动输入
      let text = "";
      try {
        text = await this.runOCR(file);
      } catch (err) {
        console.warn("OCR 失败，降级手动输入：", err);
      }
      const bar = $("ocrProgress");
      if (bar) bar.remove();
      $("ocrText").value = this.cleanOCRText(text);
      if (text) toast("已自动识别图片文字，可核对后提取", "success");
      else toast("未能自动识别，请在下方手动输入图片中的英文", "");
    } catch (err) { toast(err.message, "error"); }
  },
  // 清洗 OCR 结果：合并换行、纠正常见误识别、保留英文与常用标点
  cleanOCRText(text) {
    if (!text) return "";
    return String(text)
      .replace(/[|｜]/g, "I")
      .replace(/\s+/g, " ")
      .trim();
  },
  async extractWords() {
    const text = $("ocrText").value.trim();
    if (!text) { toast("请先输入或识别图片中的英文文字", "error"); return; }
    this.state.ocrText = text;
    toast("正在提取单词...");
    try {
      const d = await Api.post("/vision/extract", { text, image_url: this.state.imageUrl || "" });
      this.state.visionResult = d;
      await this.render();
      toast(`识别到 ${d.words.length} 个单词`, "success");
    } catch (err) { toast(err.message, "error"); }
  },
  async addVocab(word, meaning, example, phonetic) {
    try {
      const d = await Api.post("/vision/vocab/add", {
        word, meaning, example, phonetic, source: "image", image_url: this.state.imageUrl || "",
      });
      toast(d.message, "success");
      this.refreshStreak();
    } catch (err) { toast(err.message, "error"); }
  },
  async searchWord() {
    const kw = $("wordSearch").value.trim();
    try {
      const d = await Api.get("/vision/wordbank?keyword=" + encodeURIComponent(kw));
      this.state.searchResult = d.words.map(w => `
        <div class="word-card" style="margin-top:10px">
          <div class="word-card-main"><div class="word-card-word">${esc(w.word)} <span class="word-card-phonetic">${esc(w.phonetic)}</span></div>
          <div class="word-card-meaning">${esc(w.meaning)}</div><div class="word-card-example">${esc(w.example)}</div></div>
          <button class="btn btn-primary btn-sm" onclick="App.addVocab('${esc(w.word)}','${esc(w.meaning).replace(/'/g, "\\'")}','${esc(w.example).replace(/'/g, "\\'")}','${esc(w.phonetic)}')">＋</button>
          <button class="icon-btn" onclick="speak('${esc(w.word)}')">🔊</button>
        </div>`).join("") || `<div class="empty">未找到相关单词</div>`;
      $("wordSearchResult").innerHTML = this.state.searchResult;
    } catch (err) { toast(err.message, "error"); }
  },
  openAddVocab() {
    this.openModal("手动添加生词", `
      <div class="form-row"><label>单词</label><input id="nvWord" placeholder="如：beneficial" /></div>
      <div class="form-row"><label>释义</label><input id="nvMean" placeholder="有益的" /></div>
      <div class="form-row"><label>例句（选填）</label><input id="nvExam" /></div>
      <button class="btn btn-primary btn-block" onclick="App.saveVocab()">保存</button>`);
  },
  async saveVocab() {
    const word = $("nvWord").value.trim();
    if (!word) { toast("请输入单词", "error"); return; }
    try {
      const d = await Api.post("/vision/vocab/add", {
        word, meaning: $("nvMean").value.trim(), example: $("nvExam").value.trim(), source: "manual",
      });
      toast(d.message, "success"); this.closeModal(); await this.render();
    } catch (err) { toast(err.message, "error"); }
  },
  async deleteVocab(id) {
    if (!confirm("确定从生词本移除该单词吗？")) return;
    await Api.del("/vision/vocab/" + id).catch(() => {});
    toast("已移除"); await this.render();
  },

  /* ---------- 单词游戏 ---------- */
  async startGame(type) {
    this.state.gameType = type;
    this.state.gameIdx = 0; this.state.gameTotal = 10; this.state.gameScore = 0;
    this.state.usedWords = [];
    await this.nextQuestion();
  },
  async nextQuestion() {
    if (this.state.gameIdx >= this.state.gameTotal) { await this.finishGame(); return; }
    const d = await Api.get("/game/question?game_type=" + this.state.gameType +
      "&exclude=" + (this.state.usedWords || []).join(","));
    this.state.gameQuestion = d.question;
    this.state.usedWords.push(d.question.word || d.question.answer);
    this.state.spelled = "";
    await this.render();
  },
  answerGame(idx, value) {
    const q = this.state.gameQuestion;
    if (!q || q._answered) return;
    q._answered = true;
    const ok = value === q.answer;
    if (ok) this.state.gameScore += 10;
    q.options.forEach((o, i) => {
      const el = $("gopt" + i);
      if (el) el.className = "game-opt " + (o === q.answer ? "correct" : (i === idx ? "wrong" : ""));
    });
    $("gameFeedback").innerHTML = `<span style="color:${ok ? "var(--success)" : "var(--danger)"}">${ok ? "✅ 正确！+10 分" : "❌ 正确答案：" + esc(q.answer)}</span>`;
    Api.post("/game/submit", { game_type: this.state.gameType, word: q.word, answer: value, correct: ok }).catch(() => {});
    setTimeout(() => { this.state.gameIdx++; this.nextQuestion(); }, 1000);
  },
  pickLetter(i, letter) {
    const el = $("lt" + i);
    if (!el || el.classList.contains("used")) return;
    el.classList.add("used");
    this.state.spelled = (this.state.spelled || "") + letter;
    $("spellTarget").textContent = this.state.spelled + "＿".repeat(Math.max(0, (this.state.gameQuestion.answer || "").length - this.state.spelled.length));
  },
  submitSpell() {
    const q = this.state.gameQuestion;
    const ok = this.state.spelled === q.answer;
    if (ok) this.state.gameScore += 10;
    $("gameFeedback").innerHTML = `<span style="color:${ok ? "var(--success)" : "var(--danger)"}">${ok ? "✅ 正确！+10 分" : "❌ 正确答案：" + esc(q.answer)}</span>`;
    Api.post("/game/submit", { game_type: "spell", word: q.answer, answer: this.state.spelled, correct: ok }).catch(() => {});
    setTimeout(() => { this.state.gameIdx++; this.nextQuestion(); }, 1000);
  },
  async finishGame() {
    const score = this.state.gameScore;
    await Api.post("/game/round", {
      game_type: this.state.gameType, score, total: this.state.gameTotal,
      correct_count: Math.round(score / 10),
    }).catch(() => {});
    this.state.gameQuestion = null;
    await this.render();
    toast(`本局得分 ${score} 分！`, "success");
    this.refreshStreak();
  },

  /* ---------- 智能复习 ---------- */
  toggleMeaning(i) {
    const el = document.querySelector(`#reviewCard${i} .word-card-meaning`);
    if (el) el.classList.toggle("hidden");
  },
  async reviewCard(id, known) {
    try {
      const d = await Api.post("/vision/vocab/" + id + "/review", { known });
      toast(d.message, "success");
      if (d.new_achievements) showAchievements(d.new_achievements);
      await this.render();
      this.refreshStreak();
    } catch (err) { toast(err.message, "error"); }
  },

  /* ---------- 打卡 ---------- */
  async doCheckin() {
    try {
      const d = await Api.post("/gamify/checkin", { minutes: 15, activities: "每日学习打卡" });
      toast(d.message, "success");
      if (d.new_achievements && d.new_achievements.length) showAchievements(d.new_achievements);
      await this.render(); this.refreshStreak();
    } catch (err) { toast(err.message, "error"); }
  },

  /* ---------- 错题本 ---------- */
  async deleteWrong(id) {
    if (!confirm("确定删除这条错题吗？")) return;
    await Api.del("/wrong/" + id).catch(() => {});
    toast("已删除"); await this.render();
  },
  openAddWrong() {
    this.openModal("手动添加错题", `
      <div class="form-row"><label>类型</label><select id="nwType">
        <option>语法</option><option>词汇</option><option>写作</option><option>口语</option><option>阅读</option><option>翻译</option></select></div>
      <div class="form-row"><label>题目</label><input id="nwQ" /></div>
      <div class="form-row"><label>我的答案</label><input id="nwA" /></div>
      <div class="form-row"><label>正确答案</label><input id="nwC" /></div>
      <div class="form-row"><label>解析</label><textarea id="nwAn" style="min-height:70px"></textarea></div>
      <button class="btn btn-primary btn-block" onclick="App.saveWrong()">保存</button>`);
  },
  async saveWrong() {
    try {
      await Api.post("/wrong/add", {
        question_type: $("nwType").value, question: $("nwQ").value.trim(),
        my_answer: $("nwA").value.trim(), correct_answer: $("nwC").value.trim(), analysis: $("nwAn").value.trim(),
      });
      toast("已加入错题本", "success"); this.closeModal(); await this.render();
    } catch (err) { toast(err.message, "error"); }
  },

  /* ---------- 报告 / 成就 ---------- */
  async loadReportAchievements() {
    try {
      const d = await Api.get("/gamify/achievements");
      const el = $("achieveGrid");
      if (!el) return;
      el.innerHTML = d.list.map(a => `<div class="achieve-item ${a.unlocked ? "unlocked" : ""}">
        <div class="achieve-icon">${esc(a.icon)}</div><div class="achieve-name">${esc(a.name)}</div>
        <div class="achieve-desc">${esc(a.description)}</div></div>`).join("");
    } catch (e) { /* ignore */ }
  },

  /* ---------- 资料 / 设置 / 管理 ---------- */
  openEditProfile() {
    const u = this.user;
    this.openModal("编辑个人资料", `
      <div class="form-row"><label>姓名</label><input id="epName" value="${esc(u.real_name || "")}" /></div>
      <div class="form-row"><label>班级</label><input id="epGrade" value="${esc(u.grade || "")}" /></div>
      <div class="form-row"><label>英语水平</label><select id="epLevel">
        ${["四级", "六级", "考研英语"].map(l => `<option ${l === u.english_level ? "selected" : ""}>${l}</option>`).join("")}</select></div>
      <button class="btn btn-primary btn-block" onclick="App.saveProfile()">保存</button>`);
  },
  async saveProfile() {
    try {
      await Api.post("/user/profile", {
        real_name: $("epName").value.trim(), grade: $("epGrade").value.trim(), english_level: $("epLevel").value,
      });
      toast("资料已更新", "success"); this.closeModal();
      const d = await Api.get("/user/me"); this.user = d.user; await this.render();
    } catch (err) { toast(err.message, "error"); }
  },
  openServerSetting() {
    this.openModal("服务器设置", `
      <div class="result-block blue" style="font-size:12px">
        APP 默认连接云端服务，任何网络都能用。首次使用请稍等约 1 分钟（免费云端休眠唤醒）。
        若提示连接失败，在下方填写新的云端地址（形如 <b>https://xxx.onrender.com</b>）
        或局域网地址（<b>http://192.168.x.x:8000</b>）。笔记本浏览器留空即可（自动用同源地址）。
      </div>
      <div class="form-row" style="margin-top:12px"><label>服务器地址</label>
        <input id="serverUrl" value="${esc(Config.server)}" placeholder="https://xxx.onrender.com" /></div>
      <button class="btn btn-primary btn-block" onclick="App.saveServer()">保存并测试连接</button>`);
  },
  async saveServer() {
    Config.server = $("serverUrl").value.trim();
    try {
      const d = await Api.get("/health");
      toast("连接成功！服务端 v" + d.version, "success");
      this.closeModal();
    } catch (err) { toast("连接失败：" + err.message, "error"); }
  },
  openCreateUser() {
    this.openModal("新增用户", `
      <div class="form-row"><label>用户名</label><input id="cuName" /></div>
      <div class="form-row"><label>密码</label><input id="cuPwd" type="password" /></div>
      <div class="form-row"><label>角色</label><select id="cuRole"><option>student</option><option>teacher</option><option>admin</option></select></div>
      <div class="form-row"><label>姓名</label><input id="cuReal" /></div>
      <button class="btn btn-primary btn-block" onclick="App.createUser()">创建</button>`);
  },
  async createUser() {
    try {
      await Api.post("/system/admin/users", {
        username: $("cuName").value.trim(), password: $("cuPwd").value,
        role: $("cuRole").value, real_name: $("cuReal").value.trim(),
      });
      toast("用户已创建", "success"); this.closeModal(); await this.render();
    } catch (err) { toast(err.message, "error"); }
  },
  async deleteUser(id) {
    if (!confirm("确定删除该用户吗？")) return;
    try { await Api.del("/system/admin/users/" + id); toast("已删除"); await this.render(); }
    catch (err) { toast(err.message, "error"); }
  },

  /* ---------- 教师工作台 / 管理控制台 ---------- */
  async switchTab(id) {
    if (this.page === "teacher") this.state.teacherTab = id;
    else if (this.page === "admin") { this.state.adminTab = id; this.state.allUsers = null; this.state.allLogs = null; }
    await this.render();
  },

  async openStudentDetail(sid) {
    try {
      const d = await Api.get("/system/teacher/student/" + sid);
      const s = d.student, o = d.overview;
      const qaBlock = (title, q, mine, right, analysis) => `<div class="qa-block">
        <div class="qa-label">${title}</div>
        <div class="qa-text"><b>${esc(q)}</b></div>
        ${mine ? `<div class="qa-label" style="margin-top:8px">学生答案</div><div class="qa-text qa-mine">${esc(mine)}</div>` : ""}
        ${right ? `<div class="qa-label" style="margin-top:8px">正确答案</div><div class="qa-text qa-right">${esc(right)}</div>` : ""}
        ${analysis ? `<div class="qa-label" style="margin-top:8px">解析</div><div class="qa-text qa-analysis">${esc(analysis)}</div>` : ""}
      </div>`;
      let html = `<div class="result-block blue" style="font-size:13px">
        <b>${esc(s.real_name || s.username)}</b> · ${esc(s.grade || "未填班级")} · ${esc(s.english_level || "未填水平")}
      </div>
      <div class="stat-grid" style="margin:12px 0">
        <div class="stat-box"><div class="stat-box-num">${o.avg_score}</div><div class="stat-box-label">作文均分</div></div>
        <div class="stat-box"><div class="stat-box-num">${o.wrongs}</div><div class="stat-box-label">错题</div></div>
        <div class="stat-box"><div class="stat-box-num">${o.essays}</div><div class="stat-box-label">作文</div></div>
        <div class="stat-box"><div class="stat-box-num">${o.conversations}</div><div class="stat-box-label">口语对话</div></div>
      </div>`;
      html += `<div class="section-title">❌ 错题明细（学生错在哪）</div>`;
      html += d.wrongs.length ? d.wrongs.map(w => qaBlock(
        `${esc(w.question_type)} · ${timeStr(w.create_time)}`, w.question, w.my_answer, w.correct_answer, w.analysis
      )).join("") : `<div class="empty">暂无错题记录</div>`;
      html += `<div class="section-title">✍️ 作文与教师点评</div>`;
      html += d.essays.length ? d.essays.map(e => `<div class="qa-block">
        <div style="display:flex;justify-content:space-between"><span class="tag tag-blue">${esc(e.essay_type)}</span>
          <span class="tag ${e.score >= 75 ? 'tag-green' : 'tag-amber'}">${e.score} 分</span></div>
        <div class="qa-label" style="margin-top:8px">原文</div><div class="qa-text">${nl2br(String(e.content).slice(0, 300))}</div>
        <div class="qa-label" style="margin-top:8px">AI 点评</div><div class="qa-text qa-analysis">${nl2br(e.ai_comment)}</div>
        ${e.ai_result ? `<div class="qa-label" style="margin-top:8px">参考范文</div><div class="qa-text qa-right">${nl2br(String(e.ai_result).slice(0, 350))}</div>` : ""}
      </div>`).join("") : `<div class="empty">暂无作文记录</div>`;
      if (d.conversations.length) {
        html += `<div class="section-title">🎙️ 口语练习记录</div>`;
        html += d.conversations.map(c => `<div class="qa-block">
          <div class="qa-label">${esc(c.scene)} · ${timeStr(c.create_time)}</div>
          ${(c.messages || []).slice(0, 4).map(m => `<div class="qa-text" style="margin:6px 0;${m.role === 'ai' ? 'color:var(--text-2)' : ''}">
            <b>${m.role === 'user' ? '学生' : 'AI'}：</b>${esc(String(m.content).slice(0, 150))}</div>`).join("")}
        </div>`).join("");
      }
      if (d.learn_weak.length) {
        html += `<div class="section-title">📖 待巩固单词</div><div class="card"><div class="donut-legend">
          ${d.learn_weak.slice(0, 20).map(w => `<span class="legend-item"><span class="tag tag-amber">${esc(w.word)}</span></span>`).join("")}
        </div></div>`;
      }
      this.openModal("📋 学生学习档案", html);
    } catch (err) { toast(err.message, "error"); }
  },

  filterUsers() {
    const kw = ($("userSearch")?.value || "").toLowerCase();
    if (!this.state.allUsers) {
      Api.get("/system/admin/users").then(d => { this.state.allUsers = d.users; this._applyUserFilter(kw); });
    } else this._applyUserFilter(kw);
  },
  _applyUserFilter(kw) {
    const list = (this.state.allUsers || []).filter(u =>
      [u.username, u.real_name, u.grade].some(x => String(x || "").toLowerCase().includes(kw)));
    const el = $("userList"); if (el) el.innerHTML = userListHtml(list);
  },
  filterLogs() {
    const kw = ($("logSearch")?.value || "").toLowerCase();
    if (!this.state.allLogs) {
      Api.get("/system/admin/logs").then(d => { this.state.allLogs = d.logs.slice(0, 100); this._applyLogFilter(kw); });
    } else this._applyLogFilter(kw);
  },
  _applyLogFilter(kw) {
    const list = (this.state.allLogs || []).filter(l =>
      [l.action, l.detail, l.username].some(x => String(x || "").toLowerCase().includes(kw)));
    const el = $("logList"); if (el) el.innerHTML = logListHtml(list);
  },
  openResetPwd(id, username) {
    this.openModal("重置密码", `
      <div class="result-block blue" style="font-size:13px">为 <b>${esc(username)}</b> 设置新密码</div>
      <div class="form-row" style="margin-top:12px"><label>新密码（至少 6 位）</label><input id="rpPwd" type="password" /></div>
      <button class="btn btn-primary btn-block" onclick="App.saveResetPwd(${id})">确认重置</button>`);
  },
  async saveResetPwd(id) {
    const pwd = $("rpPwd").value;
    if (pwd.length < 6) { toast("密码至少 6 位", "error"); return; }
    try {
      await Api.post("/system/admin/users/" + id + "/reset", { password: pwd });
      toast("密码已重置", "success"); this.closeModal();
    } catch (err) { toast(err.message, "error"); }
  },

  /* ---------- 弹窗 ---------- */
  openModal(title, html) {
    $("modalTitle").textContent = title;
    $("modalBody").innerHTML = html;
    $("modalMask").classList.remove("hidden");
  },
  closeModal(e) {
    if (e && e.target !== $("modalMask")) return;
    $("modalMask").classList.add("hidden");
  },
};

window.App = App;
window.Pages = Pages;
window.speak = speak;
window.speakFromEl = speakFromEl;

document.addEventListener("DOMContentLoaded", () => App.init());
