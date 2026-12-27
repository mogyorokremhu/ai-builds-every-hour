// Body-space helpers: convert between body-local and world coordinates.
import { apply, applyInv, applyVector, applyVectorInv } from './transform.js';
import { worldCenter, pointVelocity } from './body.js';

export const getWorldPoint = (b, local) => apply(b.xf, local);
export const getLocalPoint = (b, world) => applyInv(b.xf, world);
export const getWorldVector = (b, local) => applyVector(b.xf, local);
export const getLocalVector = (b, world) => applyVectorInv(b.xf, world);

/** Velocity of a point given in local coordinates, expressed in world space. */
export const localPointVelocity = (b, local) => pointVelocity(b, getWorldPoint(b, local));

/** Local-space position of the centre of mass in world coordinates (alias for clarity). */
export const worldCentre = worldCenter;
