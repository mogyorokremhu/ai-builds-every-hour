// Beeper abstraction: a silent stub (for tests/Node) and a square-wave Web Audio beeper (browser).
export class SilentBeeper {
  constructor() {
    this.on = false;
    this.starts = 0;
    this.stops = 0;
  }

  start() {
    if (!this.on) { this.on = true; this.starts++; }
  }

  stop() {
    if (this.on) { this.on = false; this.stops++; }
  }

  /** Set the buzzer state; only transitions are counted. */
  set(active) {
    if (active) this.start(); else this.stop();
  }
}

export class WebAudioBeeper extends SilentBeeper {
  /** @param {{audioContext?: AudioContext, frequency?: number, volume?: number}} [opts] */
  constructor({ audioContext = null, frequency = 440, volume = 0.05 } = {}) {
    super();
    this.ctx = audioContext;
    this.frequency = frequency;
    this.volume = volume;
    this.osc = null;
  }

  start() {
    if (this.on) return;
    const Ctx = this.ctx ?? (typeof AudioContext !== 'undefined' ? new AudioContext() : null);
    if (!Ctx) return super.start(); // no audio available: behave as the stub
    this.ctx = Ctx;
    const osc = Ctx.createOscillator();
    const gain = Ctx.createGain();
    osc.type = 'square';
    osc.frequency.value = this.frequency;
    gain.gain.value = this.volume;
    osc.connect(gain).connect(Ctx.destination);
    osc.start();
    this.osc = osc;
    super.start();
  }

  stop() {
    if (!this.on) return;
    if (this.osc) { this.osc.stop(); this.osc.disconnect(); this.osc = null; }
    super.stop();
  }
}

/** Create the right beeper for the environment. */
export function createBeeper() {
  return typeof AudioContext !== 'undefined' ? new WebAudioBeeper() : new SilentBeeper();
}
