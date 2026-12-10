// Header controls: copy a share link for this galaxy, and watch the autoplay demo.
import { shareUrl, encodeShare } from '../core/share.js';
import { recordDemo, playDemo } from '../economy/demo.js';

/** Build the share link for a game state. */
export function linkFor(state, base) {
  return shareUrl(base, { seed: state.seed, ...state.settings });
}

/** Mount 🔗 Share and ▶ Demo buttons into the header. Returns {share, demo} handles for tests. */
export function mountShare(doc, win, state, infoEl) {
  const header = doc.querySelector('header');
  if (!header) return null;
  const mk = (label, title) => { const b = doc.createElement('button'); b.type = 'button'; b.textContent = label; b.title = title; b.setAttribute('aria-label', title); header.appendChild(b); return b; };
  const shareBtn = mk('🔗', 'Copy a share link for this galaxy');
  const demoBtn = mk('▶', 'Watch a trading demo (autoplay)');
  let player = null;
  const say = (html) => { if (infoEl) infoEl.innerHTML = html; };
  shareBtn.addEventListener('click', async () => {
    const url = linkFor(state, win.location.href), code = encodeShare({ seed: state.seed, ...state.settings });
    try { await win.navigator.clipboard.writeText(url); say(`Link copied.<br>Code: <b>${code}</b>`); }
    catch { say(`Share this link:<br><small>${url}</small><br>Code: <b>${code}</b>`); }
  });
  demoBtn.addEventListener('click', () => {
    if (player) { player.stop(); player = null; demoBtn.textContent = '▶'; say('Demo stopped.'); return; }
    const demo = recordDemo(state.seed, 90);
    const lines = [];
    demoBtn.textContent = '⏹';
    player = playDemo(demo, state.galaxy, (l) => { lines.push(l); say(lines.slice(-8).join('<br>')); }, { onDone: () => { player = null; demoBtn.textContent = '▶'; } });
  });
  return { shareBtn, demoBtn };
}
