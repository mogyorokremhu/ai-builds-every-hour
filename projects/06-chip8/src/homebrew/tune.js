// Homebrew ROM 10: Tune, a chip tune player. It loads an XO-CHIP square-wave pattern (F002), sets the pitch per note
// (Fx3A) and holds each note with the sound timer while the delay timer measures its length. Each note also draws a
// 3x3 dot on screen (x = note number * 4, y = note height), so the melody ("Ode to Joy") appears as a staircase.
// When the song ends, press any key to hear it again one semitone higher (wraps after 7 semitones).
// Table row = pitch, duration in 60 Hz ticks, dot y; pitch 255 ends the song.
// Registers: V0 pitch, V1 duration, V2 dot y, V3 timer poll, V4 plays so far, V5 table offset, V6 dot x, V7 key,
// V8 transposition in pitch units (4 per semitone).
export const TUNE_BASE_PITCH = 64;
export const TUNE_PITCH_PER_SEMITONE = 4;
/** [semitones above C, duration in ticks] for each note of the melody. */
export const TUNE_NOTES = [
  [4, 15], [4, 15], [5, 15], [7, 15], [7, 15], [5, 15], [4, 15], [2, 15],
  [0, 15], [0, 15], [2, 15], [4, 15], [4, 22], [2, 8], [2, 30],
];
export const TUNE_WAVE = Array(16).fill(0xf0);
/** Pitch register value written for note i on the first play. */
export const tunePitch = (semitones) => TUNE_BASE_PITCH + semitones * TUNE_PITCH_PER_SEMITONE;
const row = ([s, d]) => `  db ${tunePitch(s)}, ${d}, ${28 - s * 2}`;

export const TUNE_SOURCE = `
; Tune — Ode to Joy as XO-CHIP audio. Any key after the song replays it a semitone higher.
  ld v4, 0
  ld v8, 0
start:
  cls
  ld v5, 0
  ld v6, 0
  ld i, wave
  audio
next:
  ld i, tune
  add i, v5
  ld v2, [i]             ; V0 pitch, V1 duration, V2 dot y
  sne v0, 255
  jp done
  add v0, v8             ; transpose
  pitch v0
  ld st, v1              ; sound timer keeps the note sounding
  ld dt, v1              ; delay timer measures its length
  ld i, dot
  drw v6, v2, 3
  add v6, 4
  add v5, 3
hold:
  ld v3, dt
  se v3, 0
  jp hold
  jp next
done:
  add v4, 1
  add v8, ${TUNE_PITCH_PER_SEMITONE}
  sne v8, ${TUNE_PITCH_PER_SEMITONE * 7}
  ld v8, 0
  ld v7, k
  jp start
dot:
  db 0xe0, 0xe0, 0xe0
wave:
  db ${TUNE_WAVE.join(', ')}
tune:
${TUNE_NOTES.map(row).join('\n')}
  db 255, 0, 0
`;
