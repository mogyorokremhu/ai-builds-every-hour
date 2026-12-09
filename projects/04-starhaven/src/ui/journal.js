// Mission journal panel: active contracts with deadlines, story chain progress, recent history.
import { ensureMissions, daysLeft, trackList, abandonContract, MAX_ACTIVE } from '../missions/journal.js';
import { ensureStories, currentStep } from '../missions/stories.js';

const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

/** Human label for the time left on a contract. */
export function deadlineLabel(days) {
  if (days < 0) return `overdue by ${-days}d`;
  if (days === 0) return 'due today';
  return `${days}d left`;
}

/** Pure view-model used by the DOM panel and tests. */
export function journalView(state, historyLimit = 5) {
  const m = ensureMissions(state);
  const sys = (id) => (state.galaxy.systems[id] ? state.galaxy.systems[id].name : `#${id}`);
  const active = m.active.map((c) => {
    const d = daysLeft(state, c);
    return {
      id: c.id, title: c.title, type: c.type, difficulty: c.difficulty, reward: c.reward,
      destination: sys(c.stage === 'return' && c.returnTo != null ? c.returnTo : c.to),
      stage: c.stage, daysLeft: d, label: deadlineLabel(d), urgent: d <= 2,
    };
  }).sort((a, b) => a.daysLeft - b.daysLeft);
  const chains = ensureStories(state).active.map((run) => {
    const cs = currentStep(run);
    return { id: run.chainId, name: cs.chain.name || run.chainId, progress: `${cs.index + 1}/${cs.total}`, target: sys(cs.target), kind: cs.step.kind };
  });
  const history = m.history.slice(0, historyLimit).map((c) => ({ id: c.id, title: c.title, status: c.status, endDay: c.endDay }));
  return { slots: `${m.active.length}/${MAX_ACTIVE}`, active, chains, history, tracked: trackList(state).length };
}

export function mountJournalPanel(el, state, onChange = () => {}) {
  function render() {
    const v = journalView(state);
    el.innerHTML = `<h2>Journal <small>${v.slots}</small></h2>
<ul>${v.active.map((c) => `<li class="${c.urgent ? 'urgent' : ''}"><b>${esc(c.title)}</b><br><small>${esc(c.type)} · ${esc(c.difficulty)} · ${c.reward} cr · → ${esc(c.destination)} · ${esc(c.label)}</small> <button data-abandon="${esc(c.id)}">Abandon</button></li>`).join('') || '<li><small>No active contracts.</small></li>'}</ul>
${v.chains.length ? `<h3>Stories</h3><ul>${v.chains.map((c) => `<li><b>${esc(c.name)}</b> step ${c.progress} (${esc(c.kind)}) → ${esc(c.target)}</li>`).join('')}</ul>` : ''}
${v.history.length ? `<h3>Recent</h3><ul>${v.history.map((h) => `<li><small>${esc(h.status)} — ${esc(h.title)} (day ${h.endDay})</small></li>`).join('')}</ul>` : ''}`;
    el.querySelectorAll('[data-abandon]').forEach((b) => b.addEventListener('click', () => { abandonContract(state, b.dataset.abandon); render(); onChange(); }));
  }
  render();
  return { render };
}
