// Import/export scene files in the browser (task 11.6).
// Pure helpers (filename, payload, parse+limits) plus thin DOM glue that takes the document as an argument,
// so everything is testable under Node with a fake document.
import { sceneToJson } from './scene_serialize.js';
import { worldFromJson } from './scene_deserialize.js';

export const SCENE_MIME = 'application/json';
export const SCENE_EXT = '.scene.json';
export const MAX_SCENE_BYTES = 2 * 1024 * 1024;

/** Turn any title into a safe file name ending in .scene.json. */
export function sceneFilename(name = 'scene') {
  const base = String(name).trim().toLowerCase().replace(/\.scene\.json$|\.json$/, '')
    .replace(/[^a-z0-9._-]+/g, '-').replace(/^[-.]+|[-.]+$/g, '').slice(0, 60);
  return (base || 'scene') + SCENE_EXT;
}

/** Everything needed to hand a world to the user as a file. */
export function exportSceneFile(world, name = 'scene') {
  const text = sceneToJson(world, 2) + '\n';
  return { filename: sceneFilename(name), mime: SCENE_MIME, text, bytes: new TextEncoder().encode(text).length };
}

/** Parse the text of an uploaded scene file into a world; enforces a size limit and strips a BOM. */
export function importSceneText(text, { maxBytes = MAX_SCENE_BYTES } = {}) {
  if (typeof text !== 'string' || text.trim() === '') throw new Error('scene file is empty');
  if (new TextEncoder().encode(text).length > maxBytes) throw new Error(`scene file is larger than ${maxBytes} bytes`);
  return worldFromJson(text.charCodeAt(0) === 0xfeff ? text.slice(1) : text).world;
}

/** Trigger a browser download using a Blob + temporary <a download>. `doc`/`URLApi` default to the globals. */
export function downloadSceneFile(world, name, doc = globalThis.document, URLApi = globalThis.URL) {
  const f = exportSceneFile(world, name);
  const url = URLApi.createObjectURL(new Blob([f.text], { type: f.mime }));
  const a = doc.createElement('a');
  a.href = url;
  a.download = f.filename;
  doc.body.appendChild(a);
  a.click();
  a.remove();
  URLApi.revokeObjectURL(url);
  return f;
}

/** Open a file picker; resolves with { world, filename } or rejects with a readable error. */
export function pickSceneFile(doc = globalThis.document, opts = {}) {
  return new Promise((resolve, reject) => {
    const input = doc.createElement('input');
    input.type = 'file';
    input.accept = '.json,application/json';
    input.onchange = async () => {
      const file = input.files && input.files[0];
      if (!file) return reject(new Error('no file chosen'));
      if (file.size > (opts.maxBytes ?? MAX_SCENE_BYTES)) return reject(new Error('scene file is too large'));
      try { resolve({ world: importSceneText(await file.text(), opts), filename: file.name }); }
      catch (e) { reject(e); }
    };
    input.click();
  });
}
