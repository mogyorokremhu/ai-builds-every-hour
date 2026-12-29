// Scene (task 10.7): a car. A box chassis carried by two circular wheels on motorised revolute
// "wheel joints" (the hub is the joint anchor). Motor speed and torque set how hard it drives.
import { addBody } from './world.js';
import { createBody, DYNAMIC } from './body.js';
import { box, circle } from './shapes.js';
import { createRevoluteJoint } from './revolute_joint.js';
import { createJointList } from './joint.js';
import { registerScene, addGround } from './scenes.js';

/**
 * Build a car with its wheels resting at `y` (ground top) and the chassis centred on `x`.
 * opts: { wheelRadius, wheelBase, driveSpeed (rad/s, negative = rolls to +x), maxTorque, scale, density }
 * Returns { chassis, wheels: [rear, front], joints }.
 */
export function buildCar(world, {
  x = 0, y = 0, scale = 1, wheelRadius = 0.35, wheelBase = 2.2,
  driveSpeed = -12, maxTorque = 120, density = 1, friction = 0.9,
} = {}) {
  const joints = world.joints ?? (world.joints = createJointList());
  const r = wheelRadius * scale, half = (wheelBase * scale) / 2;
  const hubY = y + r;
  const chassis = addBody(world, createBody({
    type: DYNAMIC, position: { x, y: hubY + 0.3 * scale }, shapes: [box(half + 0.4 * scale, 0.25 * scale)], density,
  }));
  const wheels = [], wheelJoints = [];
  for (const dir of [-1, 1]) {
    const wx = x + dir * half;
    const w = addBody(world, createBody({
      type: DYNAMIC, position: { x: wx, y: hubY }, shapes: [circle(r)], density: density * 1.5, friction,
    }));
    wheels.push(w);
    wheelJoints.push(joints.add(createRevoluteJoint(chassis, w, { x: wx, y: hubY }, {
      enableMotor: true, motorSpeed: driveSpeed, maxMotorTorque: maxTorque,
    })));
  }
  return { chassis, wheels, joints: wheelJoints };
}

/** Change the drive speed of every wheel joint (rad/s); 0 with a torque limit acts as a brake. */
export function setDrive(car, speed, maxTorque) {
  for (const j of car.joints) {
    j.enableMotor = true;
    j.motorSpeed = speed;
    if (maxTorque != null) j.maxMotorTorque = maxTorque;
  }
}

/** Chassis centre x. */
export const carX = (car) => car.chassis.xf.p.x;

registerScene('car', (w, o = {}) => {
  addGround(w, 0);
  // a small ramp the car can climb
  addBody(w, createBody({ type: 'static', position: { x: 9, y: 0.2 }, angle: 0.18, shapes: [box(2.5, 0.2)] }));
  return buildCar(w, { x: o.x ?? -6, y: 0.05, driveSpeed: o.driveSpeed ?? -12 });
}, { title: 'Car', description: 'A motor-driven car on wheel joints, heading for a ramp.' });
