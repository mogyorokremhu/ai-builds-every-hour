// Public assembler API.
import { diagnose, formatReport } from './diagnostics.js';

export { assemble, evalExpr, DEFAULT_ORIGIN } from './assembler.js';
export { expandMacros } from './macros.js';
export { resolveConditionals, evalCondition } from './conditional.js';
export { resolveIncludes, applyModules, linkSource } from './includes.js';
export { symbolTable, formatSymbols, formatFullListing, memoryMap, assembleWithReport, constantNames } from './listing.js';
export { AsmError } from './tokenizer.js';
export { diagnose, formatDiagnostic, formatReport, suggest } from './diagnostics.js';

/** Assemble to a Uint8Array; throws Error with a full multi-error report on failure. */
export function assembleToBytes(source, { origin, file = '<input>' } = {}) {
  const d = diagnose(source, { origin });
  if (!d.ok) {
    const err = new Error(formatReport(d.errors, source, file));
    err.errors = d.errors;
    throw err;
  }
  return d.result.bytes;
}

/** Assemble to a lowercase hex string (handy for tests and copy/paste). */
export function assembleToHex(source, opts) {
  return [...assembleToBytes(source, opts)].map((b) => b.toString(16).padStart(2, '0')).join('');
}

/** Human-readable listing: address, bytes, source text. */
export function formatListing(result) {
  return result.listing.map((l) => {
    const b = l.bytes.map((x) => x.toString(16).padStart(2, '0')).join('');
    return `${l.addr.toString(16).padStart(4, '0')}  ${b.padEnd(8)}  ${l.text}`;
  }).join('\n');
}
