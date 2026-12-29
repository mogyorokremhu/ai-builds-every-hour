// Device-pixel-ratio aware canvas resize and a fixed-timestep redraw loop.

/** Compute backing-store size and CSS size for a canvas given its layout box and the device pixel ratio. */
export function canvasMetrics(cssWidth, cssHeight, dpr = 1, maxDim = 4096) {
  const ratio = Number.isFinite(dpr) && dpr > 0 ? dpr : 1;
  let w = Math.max(1, Math.round(cssWidth * ratio));
  let h = Math.max(1, Math.round(cssHeight * ratio));
  let scale = ratio;
  const big = Math.max(w, h);
  if (big > maxDim) {
    const k = maxDim / big;
    w = Math.max(1, Math.round(w * k));
    h = Math.max(1, Math.round(h * k));
    scale = ratio * k;
  }
  return { cssWidth, cssHeight, pixelWidth: w, pixelHeight: h, scale };
}

/** Resize a canvas and its camera. The camera works in CSS pixels; the context is scaled to device pixels. */
export function resizeCanvas(canvas, camera, cssWidth, cssHeight, dpr = 1) {
  const m = canvasMetrics(cssWidth, cssHeight, dpr);
  canvas.width = m.pixelWidth;
  canvas.height = m.pixelHeight;
  if (canvas.style) {
    canvas.style.width = `${cssWidth}px`;
    canvas.style.height = `${cssHeight}px`;
  }
  camera.resize(cssWidth, cssHeight);
  return m;
}

/** Apply the device scale to a context before drawing a frame (resets any previous transform). */
export function beginFrame(ctx, metrics, clearColor = null) {
  ctx.setTransform(metrics.scale, 0, 0, metrics.scale, 0, 0);
  if (clearColor) {
    ctx.fillStyle = clearColor;
    ctx.fillRect(0, 0, metrics.cssWidth, metrics.cssHeight);
  } else {
    ctx.clearRect(0, 0, metrics.cssWidth, metrics.cssHeight);
  }
}

/**
 * Fixed-timestep loop: calls step(dt) zero or more times per frame then render(alpha).
 * Drive it with tick(nowSeconds) from requestAnimationFrame (or a test).
 */
export function createLoop({ step, render, dt = 1 / 60, maxSteps = 5 }) {
  let last = null;
  let acc = 0;
  let frames = 0;
  return {
    tick(now) {
      if (last === null) last = now;
      acc += Math.min(now - last, dt * maxSteps);
      last = now;
      let n = 0;
      while (acc >= dt && n < maxSteps) {
        step(dt);
        acc -= dt;
        n++;
      }
      frames++;
      render(acc / dt);
      return n;
    },
    reset() { last = null; acc = 0; },
    get frames() { return frames; },
  };
}
