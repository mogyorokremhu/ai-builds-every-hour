// UI animations (jump warp, explosion flash, panel fade-in) that respect prefers-reduced-motion.
// The model is pure and testable in Node with fake window/element objects.
export const MOTION_KEY = 'starhaven.motion';

/** Effects: CSS class applied to the #fx overlay and how long (ms) it stays. */
export const EFFECTS = {
  jump: { cls: 'fx-jump', ms: 600 },
  explosion: { cls: 'fx-explosion', ms: 700 },
  hit: { cls: 'fx-hit', ms: 250 },
  win: { cls: 'fx-win', ms: 900 },
  panel: { cls: 'fx-panel', ms: 250 },
};

/** True when the OS asks for reduced motion. */
export function systemPrefersReduced(win) {
  try { return !!win?.matchMedia?.('(prefers-reduced-motion: reduce)')?.matches; } catch { return false; }
}

/** Stored override: 'on' | 'off' | null (follow the system). */
export function loadMotionSetting(storage) {
  try { const v = storage?.getItem(MOTION_KEY); return v === 'on' || v === 'off' ? v : null; } catch { return null; }
}

/** Are animations allowed? An explicit 'off' override or a system preference disables them. */
export function motionAllowed(setting, systemReduced) {
  if (setting === 'off') return false;
  if (setting === 'on') return true;
  return !systemReduced;
}

/**
 * Motion controller. `schedule(fn, ms)` defaults to setTimeout.
 * play(el, name) adds the effect class and removes it later; returns true when it animated.
 */
export function createMotion(win, storage = null, schedule = (fn, ms) => setTimeout(fn, ms)) {
  let setting = loadMotionSetting(storage);
  const api = {
    get setting() { return setting; },
    get enabled() { return motionAllowed(setting, systemPrefersReduced(win)); },
    setSetting(v) {
      setting = v === 'on' || v === 'off' ? v : null;
      try { if (setting) storage?.setItem(MOTION_KEY, setting); else storage?.removeItem?.(MOTION_KEY); } catch { /* ignore */ }
      return setting;
    },
    /** Cycle auto -> off -> on -> auto. */
    cycle() { return api.setSetting({ null: 'off', off: 'on', on: null }[String(setting)]); },
    play(el, name) {
      const fx = EFFECTS[name];
      if (!el || !fx || !api.enabled) return false;
      el.classList.add(fx.cls);
      schedule(() => el.classList.remove(fx.cls), fx.ms);
      return true;
    },
  };
  return api;
}

/** DOM mounter: creates the #fx overlay and a header button to cycle auto/off/on. */
export function mountMotion(doc, win, storage) {
  const m = createMotion(win, storage);
  const fx = doc.createElement('div');
  fx.id = 'fx'; fx.setAttribute('aria-hidden', 'true');
  doc.body.appendChild(fx);
  const btn = doc.createElement('button');
  btn.id = 'motion'; btn.type = 'button'; btn.setAttribute('data-tip', 'motion');
  const sync = () => {
    const label = { null: 'auto', on: 'on', off: 'off' }[String(m.setting)];
    btn.textContent = m.enabled ? '✨' : '⏸';
    btn.setAttribute('aria-label', `Animations: ${label} (click to change)`);
    btn.title = `Animations: ${label}`;
    doc.body.classList.toggle('reduce-motion', !m.enabled);
  };
  btn.addEventListener('click', () => { m.cycle(); sync(); m.play(fx, 'panel'); });
  doc.querySelector('header')?.appendChild(btn);
  sync();
  m.fx = fx; m.sync = sync;
  return m;
}
