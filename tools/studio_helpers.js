// YouTube Studio helpers (Chrome session fallback when the API upload is not used). Proven 5 Dec 2026.
// Paste studio-pack.js ONCE into a Studio Shorts-list tab (Content → Shorts); do not reload that tab afterwards.
// Per Short: await __open('<videoId>'); await __fill();  → click "No, AI wasn't used" (shadow DOM: use find + click)
//            await __toVis(); then date: click (510,405), ctrl+a, type "Dec 7, 2026", Enter;
//            time: click (640,405), ctrl+a, type "12:00 PM", Enter;  await __done();
window.__sleep = ms => new Promise(r => setTimeout(r, ms));
window.__open = async (id) => {
  const row = [...document.querySelectorAll('ytcp-video-row')].find(r => r.innerHTML.includes(id));
  const b = [...row.querySelectorAll('ytcp-button, button')].find(x => /Edit draft/.test(x.innerText));
  b.click(); await __sleep(3500);
  return document.querySelector('ytcp-uploads-dialog')?.innerText.match(/S\d\d_\w+\.mp4/)?.[0];
};
window.__fill = async () => {
  const d = document.querySelector('ytcp-uploads-dialog');
  const file = d.innerText.match(/S\d\d_\w+\.mp4/)?.[0]; const k = file.slice(0, 3); const [t, desc] = __D[k];
  const tb = [...d.querySelectorAll('#textbox')];
  const set = (el, txt) => { el.focus(); document.execCommand('selectAll'); document.execCommand('insertText', false, txt); };
  set(tb[0], t); set(tb[1], desc);
  d.querySelector('ytcp-video-metadata-playlists ytcp-dropdown-trigger, ytcp-video-metadata-playlists #basics').click(); await __sleep(900);
  const it = [...document.querySelectorAll('ytcp-playlist-dialog tp-yt-paper-checkbox, ytcp-checkbox-lit')]
    .find(e => /Psychology that moves you/.test(e.innerText || e.parentElement.innerText));
  if (it && it.getAttribute('aria-checked') !== 'true' && !it.hasAttribute('checked')) it.click();
  await __sleep(300);
  const done = [...document.querySelectorAll('ytcp-playlist-dialog ytcp-button, ytcp-button')].find(b => b.innerText.trim() === 'Done' && b.offsetParent);
  done && done.click(); await __sleep(500);
  const adv = d.querySelector('#toggle-button'); if (adv && /Show/.test(adv.innerText)) adv.click(); await __sleep(800);
  const r = [...d.querySelectorAll('tp-yt-paper-radio-button')].find(x => x.innerText.trim().startsWith('No, my video doesn'));
  r && r.click();
  return JSON.stringify({ file, title: tb[0].innerText, dlen: tb[1].innerText.length,
    pl: d.querySelector('ytcp-video-metadata-playlists')?.innerText.trim(), sched: __D[k].slice(2) });
};
window.__toVis = async () => {
  const d = document.querySelector('ytcp-uploads-dialog');
  for (let i = 0; i < 3; i++) { d.querySelector('#next-button').click(); await __sleep(900); }
  const ex = d.querySelector('#second-container-expand-button'); ex && ex.click(); await __sleep(800); return 'ok';
};
window.__done = async () => {
  document.querySelector('ytcp-uploads-dialog #done-button').click(); await __sleep(3000);
  const t = document.querySelector('ytcp-video-share-dialog')?.innerText.replace(/\s+/g, ' ').slice(0, 110);
  const c = [...document.querySelectorAll('ytcp-video-share-dialog ytcp-button')].find(b => /Close/.test(b.innerText));
  c && c.click(); await __sleep(2500); return t;
};
// Related video on an edit page (/video/<id>/edit): open picker, then click the tile (grid ordered by date;
// search box needs a 2nd try). Picker lists PUBLIC videos only – scheduled long videos can't be chosen yet.
window.__openRelated = async () => {
  const lab = [...document.querySelectorAll('*')].find(e => e.children.length == 0 && e.textContent.trim() === 'Related video');
  let b = lab; for (let i = 0; i < 6 && b && b.getAttribute('role') !== 'button'; i++) b = b.parentElement;
  b.scrollIntoView(); b.click(); await __sleep(2000); return 'ok';
};
'ok'
