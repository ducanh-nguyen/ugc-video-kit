// Flow page helpers v2. Inject once per page load (javascript_tool). Re-inject after any navigation/reload.
// Batch submit: await __runJob([{name:"C04", ings:["F04","retinol_tube.png","character.jpg"], len:"10s", prompt:"..."}, ...])
// Before a batch: set mode (Image/Video), aspect, model, xN once by hand; __runJob only sets length for video.
(() => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const lab = x => (x.getAttribute('aria-label') || x.innerText || '').trim();
  window.__btn = l => [...document.querySelectorAll('button')].find(x => lab(x) === l);
  window.__box = () => document.querySelector('[aria-label="What do you want to create?"]');
  window.__sp = l => { const b = __btn(l); if (!b) return null; const q = b.getBoundingClientRect(), k = 1568 / innerWidth; return [Math.round((q.x + q.width / 2) * k), Math.round((q.y + q.height / 2) * k)]; };
  window.__chips = () => { const e = __box(); let c = e; for (let i = 0; i < 6 && c; i++) { c = c.parentElement; const n = c.querySelectorAll('img').length; if (n) return n; } return 0; };
  window.__submitted = () => { const e = __box(); return !e || e.innerText.trim().length === 0; };
  window.__pastePrompt = async t => { const e = __box(); e.focus(); const dt = new DataTransfer(); dt.setData('text/plain', t); e.dispatchEvent(new ClipboardEvent('paste', { clipboardData: dt, bubbles: true, cancelable: true })); await sleep(600); return e.innerText.replace(/\n+$/, '').length; };
  // set the value of a React-controlled input
  const setInput = (el, v) => { const s = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set; s.call(el, v); el.dispatchEvent(new Event('input', { bubbles: true })); };
  // add one ingredient by exact asset name; images only (skips videos with the same words)
  window.__addIng = async name => {
    const before = __chips();
    __btn('Add ingredients to the prompt box').click(); await sleep(700);
    const s = document.querySelector('[aria-label="Search assets"]'); if (!s) return 'no picker';
    setInput(s, name); await sleep(1500);
    const opts = [...document.querySelectorAll('[aria-label="Asset list"] [role=option]')];
    const o = opts.find(x => { const t = x.innerText.split('\n'); return t[0].trim() === name && /Image/.test(t[1] || ''); }) || opts.find(x => /Image/.test(x.innerText));
    if (!o) { document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true })); return 'not found: ' + name; }
    o.click(); await sleep(800);
    return __chips() > before ? 'ok' : 'chip not added: ' + name;
  };
  window.__setLen = async s => {
    const chip = [...document.querySelectorAll('button')].find(x => /Video ·/.test(x.innerText)); if (!chip) return 'no video chip';
    if (chip.innerText.includes('· ' + s)) return 'ok';
    chip.click(); await sleep(600);
    const b = [...document.querySelectorAll('button,[role=radio],[role=tab]')].find(x => x.innerText.trim() === s); if (!b) return 'no ' + s;
    b.click(); await sleep(400); document.body.click(); await sleep(300);
    return [...document.querySelectorAll('button')].find(x => /Video ·/.test(x.innerText)).innerText.includes('· ' + s) ? 'ok' : 'len not set';
  };
  window.__submit = async () => { __btn('Start generation').click(); for (let i = 0; i < 10; i++) { await sleep(500); if (__submitted()) return 'ok'; } return 'not submitted'; };
  // one job item: clear, ingredients, length, prompt, submit
  window.__runOne = async j => {
    if (__btn('Clear prompt')) { __btn('Clear prompt').click(); await sleep(400); }
    for (const n of j.ings) { const r = await __addIng(n); if (r !== 'ok') return j.name + ' FAIL ' + r; }
    if (j.len) { const r = await __setLen(j.len); if (r !== 'ok') return j.name + ' FAIL ' + r; }
    const L = await __pastePrompt(j.prompt); if (L !== j.prompt.length) return j.name + ' FAIL paste ' + L + '/' + j.prompt.length;
    if (__chips() !== j.ings.length) return j.name + ' FAIL chips ' + __chips();
    const s = await __submit(); return j.name + ' ' + (s === 'ok' ? 'ok' : 'FAIL ' + s) + ' (' + j.ings.length + ' ings' + (j.len ? ', ' + j.len : '') + ')';
  };
  // run a list; stops at first failure so prompts never merge. Call in chunks of ~4 to stay under the JS timeout.
  window.__runJob = async list => { const out = []; for (const j of list) { const r = await __runOne(j); out.push(r); if (/FAIL/.test(r)) break; await sleep(800); } return out.join(' | '); };
  // job queue kept in the page so long prompts are sent once: __Q.push(...items); then await __runNext(4)
  window.__Q = window.__Q || [];
  window.__runNext = async (n = 4) => { const out = []; while (n-- > 0 && __Q.length) { const r = await __runOne(__Q[0]); out.push(r); if (/FAIL/.test(r)) break; __Q.shift(); await sleep(800); } return out.join(' | ') + ' | left ' + __Q.length; };
  // ---- downloads (run from inside any image/video view: the top strip lists every asset by name) ----
  window.__rename = async name => { const i = document.querySelector('input'); if (!i) return 'no title'; i.focus(); setInput(i, name); i.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', code: 'Enter', keyCode: 13, bubbles: true })); i.blur(); await sleep(800); return document.querySelector('input').value; };
  window.__goto = async label => { const b = [...document.querySelectorAll('button')].find(x => (x.getAttribute('aria-label') || '') === label); if (!b) return false; b.click(); await sleep(2500); return true; };
  // res: '720p' / '1080p' for videos, '1K' for images
  window.__dl = async (res = '720p') => { const d = [...document.querySelectorAll('button')].find(x => x.getAttribute('aria-label') === 'Download media'); if (!d) return 'no dl btn'; d.click(); await sleep(800); const m = [...document.querySelectorAll('[role=menuitem],button,li')].find(x => x.innerText.trim().startsWith(res)); if (!m) return 'no ' + res; m.click(); for (let i = 0; i < 40; i++) { await sleep(500); if (/has been downloaded/.test(document.body.innerText)) return 'ok'; } return 'no confirm'; };
  // list: [{from:'Woman holding jar speaking', to:'C15', res:'720p'}]  from = current title; to = new name (file lands as to_hash.mp4)
  window.__dlAll = async list => { const out = []; for (const it of list) { if (!(await __goto(it.from))) { out.push((it.to || it.from) + ' not found'); continue; } if (it.to && it.to !== it.from) await __rename(it.to); out.push((it.to || it.from) + ' ' + (await __dl(it.res || '720p'))); await sleep(1500); } return out.join(' | '); };
  // titles of all assets in the strip (open any asset first)
  window.__strip = () => [...document.querySelectorAll('button')].filter(x => x.getBoundingClientRect().y < 80).map(x => x.getAttribute('aria-label') || '').filter(x => x && !/^(Back|Previous|Next|Favourite|Share|Download|Move|More|Done|Settings)/.test(x));
  if (!window.__patched) { const o = HTMLInputElement.prototype.click; HTMLInputElement.prototype.click = function () { if (this.type === 'file') { window.__fileInput = this; return; } return o.call(this); }; window.__patched = 1; }
  window.__mountFileInput = () => { const f = window.__fileInput; if (!f) return false; f.id = '__fi'; f.multiple = true; document.body.appendChild(f); return true; };
  window.__pending = () => [...document.querySelectorAll('*')].filter(e => e.children.length == 0 && /^\d+%$/.test((e.textContent || '').trim())).length;
  return 'flow helpers v2 ready';
})();
