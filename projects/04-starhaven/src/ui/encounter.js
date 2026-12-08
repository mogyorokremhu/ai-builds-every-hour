// Encounter resolution UI: pending-encounter state helpers (pure, testable) and a DOM panel.
// The pending encounter lives in state.pendingEncounter so a reload mid-encounter keeps it.
import { RNG } from '../core/rng.js';
import { getEncounter, rollEncounter, canChoose, resolveChoice } from '../world/encounters.js';

/** Roll for an encounter after a leg of `days` days; stores it as pending. Returns the id or null. */
export function beginEncounter(state, days) {
  if (state.pendingEncounter) return state.pendingEncounter.id;
  const rng = new RNG(`${state.seed}:enc:${state.day}:${state.player.location}`);
  const id = rollEncounter(state, days, rng);
  state.pendingEncounter = id ? { id } : undefined;
  if (!id) delete state.pendingEncounter;
  return id;
}

const costText = (c) => Object.entries(c || {}).map(([k, v]) => `${v} ${k === 'credits' ? 'cr' : k}`).join(', ');

/** View-model for the pending encounter, or null. Choices that cannot be afforded are disabled with a reason. */
export function encounterView(state) {
  const p = state.pendingEncounter; const enc = p && getEncounter(p.id);
  if (!enc) return null;
  return {
    id: enc.id, title: enc.title, text: enc.text,
    choices: enc.choices.map((c) => {
      const ok = canChoose(state, c);
      return { id: c.id, label: c.label + (c.cost ? ` (costs ${costText(c.cost)})` : ''), disabled: !ok, reason: ok ? '' : `Cannot afford ${costText(c.cost)}` };
    }),
  };
}

/** Resolve a choice of the pending encounter; clears it on success. Returns {ok,text,notes} or null if none pending. */
export function chooseEncounter(state, choiceId) {
  const p = state.pendingEncounter; if (!p) return null;
  const rng = new RNG(`${state.seed}:encres:${state.day}:${p.id}:${choiceId}`);
  const res = resolveChoice(state, p.id, choiceId, rng);
  if (res.ok) delete state.pendingEncounter;
  return res;
}

/** Mount the modal-style panel. render() shows the pending encounter or hides the panel. */
export function mountEncounterPanel(el, state, { onResolved = () => {} } = {}) {
  el.setAttribute('role', 'dialog'); el.setAttribute('aria-live', 'assertive');
  const render = (result) => {
    const v = encounterView(state); el.innerHTML = '';
    if (!v && !result) { el.hidden = true; return; }
    el.hidden = false;
    const h = document.createElement('h2'); const p = document.createElement('p');
    if (v) {
      h.textContent = v.title; p.textContent = v.text; el.append(h, p);
      for (const c of v.choices) {
        const b = document.createElement('button'); b.textContent = c.label; b.disabled = c.disabled; b.title = c.reason;
        b.onclick = () => { const r = chooseEncounter(state, c.id); onResolved(r); render(r); };
        el.append(b);
      }
    } else {
      h.textContent = 'Outcome'; p.textContent = result.text + (result.notes.length ? ` (${result.notes.join(', ')})` : '');
      const b = document.createElement('button'); b.textContent = 'Continue'; b.onclick = () => render();
      el.append(h, p, b);
    }
    const m = el.querySelector('button:not([disabled])'); if (m) m.focus();
  };
  render();
  return { render };
}
