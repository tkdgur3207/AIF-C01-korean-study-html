// ---- 다시 시험보기 ----
const rt = $('#rt');
const idOf = q => q.e + '-' + q.n;
const byId = Object.fromEntries(Q.map(q => [idOf(q), q]));
const SEC_PER_Q = 83; // 실제 시험 90분 / 65문항 ≈ 83초
const SCOPES = [
  ['all', '전체 오답', '모의고사 3~10에서 틀린 문항 전부'],
  ['wrong', '지난 재시험에서 틀린 문항', '가장 최근 재시험 결과가 오답인 문항'],
  ['never', '아직 재시험을 안 본 문항', '한 번도 다시 풀지 않은 문항'],
  ['undone', '복습 완료 표시 안 한 문항', '오답노트에서 체크하지 않은 문항'],
];
let X = { mode: 'setup', cfg: { scope: 'all', exam: 'all', topic: 'all', n: 'all', shufQ: true, shufO: true, timed: false }, test: null, res: null, confirm: false };
let tick = null;
const shuffle = a => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const inScope = (q, sc) => {
  const id = idOf(q);
  if (sc === 'wrong') return RT.last[id] === false;
  if (sc === 'never') return RT.last[id] === undefined;
  if (sc === 'undone') return !done.has(id);
  return true;
};
const pool = c => Q.filter(q => inScope(q, c.scope) && (c.exam === 'all' || q.e === +c.exam) && (c.topic === 'all' || q.t === c.topic));
const mmss = s => `${Math.floor(s / 60)}:${String(Math.max(0, s) % 60).padStart(2, '0')}`;

const renderSetup = () => {
  const c = X.cfg, p = pool(c), n = c.n === 'all' ? p.length : Math.min(+c.n, p.length);
  const ok = Q.filter(q => RT.last[idOf(q)] === true).length, bad = Q.filter(q => RT.last[idOf(q)] === false).length;
  const hist = RT.history.slice(-10).reverse();
  rt.innerHTML = `<div class="setup"><div>
<fieldset class="fs"><legend>출제 범위</legend>${SCOPES.map(([k, t, d]) => {
    const cnt = Q.filter(q => inScope(q, k)).length;
    return `<label class="radio"><input type="radio" name="scope" value="${k}" ${c.scope === k ? 'checked' : ''}><span>${t} (${cnt}) <small>${d}</small></span></label>`;
  }).join('')}</fieldset>
<fieldset class="fs"><legend>좁히기</legend><div class="bar2">
<select id="rtExam" aria-label="모의고사 회차"><option value="all">모든 회차</option>${[...new Set(Q.map(q => q.e))].map(e => `<option value="${e}" ${String(c.exam) === String(e) ? 'selected' : ''}>모의고사 ${e}</option>`).join('')}</select>
<select id="rtTopic" aria-label="주제"><option value="all">모든 주제</option>${T.map(([k, nm]) => `<option value="${k}" ${c.topic === k ? 'selected' : ''}>${nm}</option>`).join('')}</select>
<select id="rtN" aria-label="문항 수">${['all', '10', '20', '30'].map(v => `<option value="${v}" ${c.n === v ? 'selected' : ''}>${v === 'all' ? '해당 문항 전부' : v + '문항 무작위'}</option>`).join('')}</select>
</div></fieldset>
<fieldset class="fs"><legend>시험 방식</legend>
<label class="radio"><input type="checkbox" id="rtShufQ" ${c.shufQ ? 'checked' : ''}><span>문제 순서 섞기</span></label>
<label class="radio"><input type="checkbox" id="rtShufO" ${c.shufO ? 'checked' : ''}><span>보기 순서 섞기 <small>위치로 외운 답을 막습니다</small></span></label>
<label class="radio"><input type="checkbox" id="rtTimed" ${c.timed ? 'checked' : ''}><span>시간 제한 <small>실제 시험 속도, 문항당 ${SEC_PER_Q}초</small></span></label>
</fieldset>
<button class="btn" id="rtStart" ${n ? '' : 'disabled'}>${n ? `시험 시작 · ${n}문항${c.timed ? ' · ' + mmss(n * SEC_PER_Q) : ''}` : '해당하는 문항이 없습니다'}</button>
</div><div>
<div class="card"><h3>재시험 현황</h3>
<div class="facts" style="margin:0"><div><b>${ok}</b><span>최근 재시험 맞음</span></div><div><b>${bad}</b><span>최근 재시험 틀림</span></div><div><b>${Q.length - ok - bad}</b><span>아직 안 봄</span></div></div></div>
<div class="card" style="margin-top:14px"><h3>최근 기록</h3>${hist.length ? `<div class="scroll"><table class="hist"><thead><tr><th>일시</th><th>범위</th><th style="text-align:right">점수</th></tr></thead><tbody>${hist.map(h => `<tr><td>${esc(h.d)}</td><td>${esc(h.s)}</td><td style="text-align:right;white-space:nowrap">${h.c}/${h.n} · ${Math.round(h.c / h.n * 100)}%</td></tr>`).join('')}</tbody></table></div>
<p style="margin:12px 0 0">${X.confirm ? `<span class="dlg" style="display:block">기록과 재시험 결과를 모두 지울까요? <button class="btn ghost" id="rtClrNo">취소</button> <button class="btn" id="rtClrYes">지우기</button></span>` : `<button class="btn ghost" id="rtClr">기록 지우기</button>`}</p>`
    : '<p class="note" style="margin:0">아직 기록이 없습니다. 첫 재시험을 시작해 보세요.</p>'}</div>
</div></div>`;
};

const startTest = ids => {
  const c = X.cfg;
  ids = c.shufQ ? shuffle(ids) : ids;
  const order = Object.fromEntries(ids.map(id => { const k = byId[id].options.map((_, i) => i); return [id, c.shufO ? shuffle(k) : k]; }));
  X.test = { ids, order, ans: {}, cur: 0, start: Date.now(), limit: c.timed ? ids.length * SEC_PER_Q : 0, scope: SCOPES.find(s => s[0] === c.scope)[1] + (c.exam !== 'all' ? ` · ${c.exam}회` : '') + (c.topic !== 'all' ? ` · ${tname[c.topic]}` : '') };
  X.mode = 'test'; X.confirm = false; render(); window.scrollTo(0, 0);
};

const left = () => X.test.limit ? X.test.limit - Math.floor((Date.now() - X.test.start) / 1000) : null;
const renderTest = () => {
  const t = X.test, id = t.ids[t.cur], q = byId[id], answered = Object.keys(t.ans).length, lf = left();
  rt.innerHTML = `<div class="tbar"><b>${t.cur + 1} / ${t.ids.length}</b><span class="prog"><i style="width:${answered / t.ids.length * 100}%"></i></span><span>답함 ${answered}</span>${lf !== null ? `<span class="timer${lf < 60 ? ' low' : ''}" id="rtTimer">남은 시간 ${mmss(lf)}</span>` : ''}</div>
<div class="tq"><p class="qt">${esc(q.q.replace(/^\d+\.\s*/, ''))}</p><div class="opts" role="radiogroup">${t.order[id].map((oi, di) => `<label class="opt${t.ans[id] === oi ? ' sel' : ''}"><input type="radio" name="tq" value="${oi}" ${t.ans[id] === oi ? 'checked' : ''}><span><b>${L[di]}.</b> ${esc(q.options[oi])}</span></label>`).join('')}</div></div>
<div class="nav2"><button class="btn ghost" id="rtPrev" ${t.cur ? '' : 'disabled'}>이전</button><button class="btn ghost" id="rtNext" ${t.cur < t.ids.length - 1 ? '' : 'disabled'}>다음</button><button class="btn" id="rtSubmit">제출하고 채점</button></div>
${X.confirm ? `<div class="dlg">답하지 않은 문항이 ${t.ids.length - answered}개 있습니다. 빈 문항은 오답으로 처리됩니다. 그래도 제출할까요? <button class="btn ghost" id="rtNo">계속 풀기</button> <button class="btn" id="rtYes">제출</button></div>` : ''}
<div class="pal" aria-label="문항 이동">${t.ids.map((x, i) => `<button data-go="${i}" class="${t.ans[x] !== undefined ? 'done' : ''}${i === t.cur ? ' cur' : ''}" aria-label="${i + 1}번 문항">${i + 1}</button>`).join('')}</div>
<p class="note">숫자 키 1~5로 보기 선택, 왼쪽·오른쪽 화살표로 문항 이동.</p>`;
};

const finish = () => {
  clearInterval(tick); tick = null;
  const t = X.test, wrong = [];
  t.ids.forEach(id => { const r = t.ans[id] === byId[id].answer; RT.last[id] = r; if (!r) wrong.push(id); });
  const c = t.ids.length - wrong.length, sec = Math.round((Date.now() - t.start) / 1000);
  RT.history.push({ d: new Date().toLocaleString('ko-KR', { dateStyle: 'short', timeStyle: 'short' }), s: t.scope, n: t.ids.length, c, sec });
  if (RT.history.length > 100) RT.history = RT.history.slice(-100);
  saveRT();
  X.res = { ids: t.ids, ans: t.ans, wrong, c, sec };
  X.mode = 'result'; X.test = null; render(); renderList(); window.scrollTo(0, 0);
};

const renderResult = () => {
  const r = X.res, n = r.ids.length, pct = Math.round(r.c / n * 100), pass = pct >= 70;
  const per = {}; r.ids.forEach(id => { const k = byId[id].t; per[k] = per[k] || [0, 0]; per[k][1]++; if (!r.wrong.includes(id)) per[k][0]++; });
  rt.innerHTML = `<div class="grid2"><div class="card"><p class="big" style="color:${pass ? 'var(--green)' : 'var(--red)'}">${pct}%</p>
<p style="font-size:18px;margin:8px 0 0">${n}문항 중 <b>${r.c}개</b> 정답 · 걸린 시간 ${mmss(r.sec)}</p>
<p class="pen" style="font-size:24px;margin:6px 0 0;color:${pass ? 'var(--green)' : 'var(--red)'}">${pct === 100 ? '전부 맞았어요! 이 범위는 정복했습니다.' : pass ? '합격선(70%)을 넘었어요. 틀린 것만 한 번 더!' : '아직 합격선 아래예요. 해설을 읽고 다시 도전하세요.'}</p>
<div class="bar2" style="margin-top:16px">${r.wrong.length ? `<button class="btn" id="rtAgain">틀린 ${r.wrong.length}문항만 다시 시험</button>` : ''}<button class="btn ghost" id="rtNew">새 시험 설정</button></div></div>
<div class="card"><h3>주제별 정답률</h3><div class="rows">${T.filter(([k]) => per[k]).map(([k, nm]) => `<div class="row"><span class="lb">${nm}</span><span class="tr"><i style="width:${per[k][0] / per[k][1] * 100}%;background:${per[k][0] === per[k][1] ? 'var(--green)' : 'var(--red)'}"></i></span><b>${per[k][0]}/${per[k][1]}</b></div>`).join('')}</div></div></div>
<h3 style="margin:28px 0 12px;font-size:20px">${r.wrong.length ? `틀린 문항 ${r.wrong.length}개 해설` : '틀린 문항이 없습니다'}</h3>
${r.wrong.map(id => { const q = byId[id], a = r.ans[id]; return `<div class="rw"><div class="qh"><span class="no">모의고사 ${q.e} · ${q.n}번</span><span class="tag">${tname[q.t]}</span></div><p class="qt">${esc(q.q.replace(/^\d+\.\s*/, ''))}</p>
<p class="mine">✗ 내 답: ${a === undefined ? '답하지 않음' : esc(q.options[a])}${a !== undefined && q.w[a] ? `<br><small>${fmt(q.w[a])}</small>` : ''}</p>
<p class="right">✓ 정답: ${esc(q.options[q.answer])}</p><p class="key"><b>문제 속 단서</b>${esc(q.key)}</p><div class="why"><b>정답 이유</b>${fmt(q.why)}</div>
<a class="golink" href="#notes" data-card="${id}">오답노트에서 근거까지 전체 보기 →</a></div>`; }).join('')}`;
};

const render = () => {
  clearInterval(tick); tick = null;
  if (X.mode === 'test') {
    renderTest();
    if (X.test.limit) tick = setInterval(() => { const lf = left(), el = $('#rtTimer'); if (lf <= 0) return finish(); if (el) { el.textContent = '남은 시간 ' + mmss(lf); el.classList.toggle('low', lf < 60); } }, 1000);
  } else if (X.mode === 'result') renderResult();
  else renderSetup();
};

rt.addEventListener('change', e => {
  const c = X.cfg, el = e.target;
  if (X.mode === 'test' && el.name === 'tq') { X.test.ans[X.test.ids[X.test.cur]] = +el.value; X.confirm = false; renderTest(); return; }
  if (el.name === 'scope') c.scope = el.value;
  else if (el.id === 'rtExam') c.exam = el.value;
  else if (el.id === 'rtTopic') c.topic = el.value;
  else if (el.id === 'rtN') c.n = el.value;
  else if (el.id === 'rtShufQ') c.shufQ = el.checked;
  else if (el.id === 'rtShufO') c.shufO = el.checked;
  else if (el.id === 'rtTimed') c.timed = el.checked;
  else return;
  const keep = el.id || ''; renderSetup(); if (keep) $('#' + keep)?.focus();
});
rt.addEventListener('click', e => {
  const b = e.target.closest('button, a[data-card]'); if (!b) return;
  const id = b.id;
  if (id === 'rtStart') { const c = X.cfg; let p = pool(c).map(idOf); if (c.n !== 'all') p = shuffle(p).slice(0, +c.n); startTest(p); }
  else if (id === 'rtPrev') { X.test.cur--; X.confirm = false; renderTest(); }
  else if (id === 'rtNext') { X.test.cur++; X.confirm = false; renderTest(); }
  else if (id === 'rtSubmit') { if (Object.keys(X.test.ans).length < X.test.ids.length) { X.confirm = true; renderTest(); } else finish(); }
  else if (id === 'rtYes') finish();
  else if (id === 'rtNo') { X.confirm = false; renderTest(); }
  else if (b.dataset.go !== undefined) { X.test.cur = +b.dataset.go; X.confirm = false; renderTest(); }
  else if (id === 'rtAgain') { X.cfg.shufQ = true; startTest(X.res.wrong); }
  else if (id === 'rtNew') { X.mode = 'setup'; X.res = null; render(); }
  else if (id === 'rtClr') { X.confirm = true; renderSetup(); }
  else if (id === 'rtClrNo') { X.confirm = false; renderSetup(); }
  else if (id === 'rtClrYes') { RT = { history: [], last: {} }; saveRT(); X.confirm = false; renderSetup(); renderList(); }
  else if (b.dataset.card) {
    e.preventDefault(); st.exam = 'all'; st.topic = 'all'; st.hideDone = false; $('#hideDone').checked = false; syncCtl(); renderList();
    location.hash = 'notes'; setTimeout(() => document.getElementById('q-' + b.dataset.card)?.scrollIntoView(), 30);
  }
});
document.addEventListener('keydown', e => {
  if (X.mode !== 'test' || !document.getElementById('v-retest').classList.contains('on') || e.target.matches('input[type=text],textarea,select')) return;
  const t = X.test, id = t.ids[t.cur];
  if (/^[1-5]$/.test(e.key) && +e.key <= t.order[id].length) { t.ans[id] = t.order[id][+e.key - 1]; X.confirm = false; renderTest(); }
  else if (e.key === 'ArrowRight' && t.cur < t.ids.length - 1) { t.cur++; renderTest(); }
  else if (e.key === 'ArrowLeft' && t.cur > 0) { t.cur--; renderTest(); }
});
const bootRT = data => { if (data && data.X && data.X.mode) { X = data.X; } render(); };
window.claude?.hot?.snapshot?.(() => ({ X }));
window.claude?.hot?.ready ? window.claude.hot.ready(bootRT) : bootRT(window.claude?.hot?.data ?? {});
