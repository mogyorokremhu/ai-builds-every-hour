import test from 'node:test';
import assert from 'node:assert/strict';
import { createSceneWorld } from '../src/scenes.js';
import '../src/scene_stack.js';
import { sceneToJson } from '../src/scene_serialize.js';
import { sceneFilename, exportSceneFile, importSceneText, downloadSceneFile, pickSceneFile } from '../src/scene_file.js';

test('sceneFilename sanitizes names', () => {
  assert.equal(sceneFilename('My Cool Scene!'), 'my-cool-scene.scene.json');
  assert.equal(sceneFilename('../../etc/passwd'), 'etc-passwd.scene.json');
  assert.equal(sceneFilename('a.scene.json'), 'a.scene.json');
  assert.equal(sceneFilename('***'), 'scene.scene.json');
});

test('export then import gives an equivalent world', () => {
  const w = createSceneWorld('stack');
  const f = exportSceneFile(w, 'stack test');
  assert.equal(f.filename, 'stack-test.scene.json');
  assert.ok(f.bytes > 100);
  const world = importSceneText(f.text);
  assert.equal(sceneToJson(world), sceneToJson(w));
});

test('import rejects empty, huge and invalid files; accepts a BOM', () => {
  assert.throws(() => importSceneText('  '), /empty/);
  assert.throws(() => importSceneText('x'.repeat(50), { maxBytes: 10 }), /larger/);
  assert.throws(() => importSceneText('{nope'), /not valid JSON/);
  const w = createSceneWorld('stack');
  assert.equal(sceneToJson(importSceneText('\ufeff' + sceneToJson(w))), sceneToJson(w));
});

test('downloadSceneFile builds an anchor, clicks it and revokes the URL', () => {
  const calls = [];
  const a = { click: () => calls.push('click'), remove: () => calls.push('remove') };
  const doc = { createElement: () => a, body: { appendChild: () => calls.push('append') } };
  const URLApi = { createObjectURL: () => 'blob:x', revokeObjectURL: (u) => calls.push('revoke ' + u) };
  const f = downloadSceneFile(createSceneWorld('stack'), 'Hi', doc, URLApi);
  assert.equal(a.download, 'hi.scene.json');
  assert.equal(a.href, 'blob:x');
  assert.deepEqual(calls, ['append', 'click', 'remove', 'revoke blob:x']);
  assert.equal(f.filename, 'hi.scene.json');
});

test('pickSceneFile reads the chosen file', async () => {
  const text = sceneToJson(createSceneWorld('stack'));
  const input = { click() { this.files = [{ name: 'a.json', size: text.length, text: async () => text }]; this.onchange(); } };
  const { world, filename } = await pickSceneFile({ createElement: () => input });
  assert.equal(filename, 'a.json');
  assert.equal(sceneToJson(world), text);
  const bad = { click() { this.files = []; this.onchange(); } };
  await assert.rejects(pickSceneFile({ createElement: () => bad }), /no file/);
});
