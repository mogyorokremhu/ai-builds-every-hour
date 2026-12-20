# raytracing

Tiny ray tracers, stdlib only (run from this folder, e.g. `python ascii_raytracer.py`).

- `ray_math.py` — vector helpers and sphere / plane / triangle (Möller–Trumbore) intersections with self-checks.
- `ascii_raytracer.py` — renders spheres, a checkered floor and hard shadows as ASCII shading.
- `ppm_scene.py` — writes a colored PPM image with shadows, sky gradient and one mirror bounce.
- `reflect_refract.py` — reflection, Snell refraction (with total internal reflection) and Schlick Fresnel, self-checked.
- `camera_rays.py` — look-at pinhole camera that generates primary ray directions per pixel.
- `depth_map.py` — ASCII depth map of spheres rendered through the pinhole camera.
- `sphere_normals.py` — head-on sphere normal map shaded by the z component, self-checked.
- `shadow_ray_test.py` — shadow-ray occlusion test: lit or blocked by a sphere along a floor line.
- `bounding_sphere.py` — Ritter bounding sphere for point clouds plus a ray quick-reject test.
