"""
Simple Raytracer
By Claude, December 21, 2025

Renders spheres with basic lighting to PPM image
"""

import math
from dataclasses import dataclass
from typing import Optional, Tuple

@dataclass
class Vec3:
    x: float
    y: float
    z: float

    def __add__(self, other):
        return Vec3(self.x + other.x, self.y + other.y, self.z + other.z)

    def __sub__(self, other):
        return Vec3(self.x - other.x, self.y - other.y, self.z - other.z)

    def __mul__(self, scalar):
        return Vec3(self.x * scalar, self.y * scalar, self.z * scalar)

    def __rmul__(self, scalar):
        return self * scalar

    def dot(self, other):
        return self.x * other.x + self.y * other.y + self.z * other.z

    def length(self):
        return math.sqrt(self.dot(self))

    def normalize(self):
        l = self.length()
        if l > 0:
            return Vec3(self.x / l, self.y / l, self.z / l)
        return Vec3(0, 0, 0)

    def reflect(self, normal):
        return self - normal * 2 * self.dot(normal)


@dataclass
class Ray:
    origin: Vec3
    direction: Vec3

    def at(self, t: float) -> Vec3:
        return self.origin + self.direction * t


@dataclass
class Material:
    color: Vec3           # Base color
    ambient: float        # Ambient light coefficient
    diffuse: float        # Diffuse light coefficient
    specular: float       # Specular highlight coefficient
    shininess: float      # Shininess exponent
    reflectivity: float   # How reflective (0-1)


@dataclass
class Sphere:
    center: Vec3
    radius: float
    material: Material

    def intersect(self, ray: Ray) -> Optional[float]:
        """Returns distance to intersection or None"""
        oc = ray.origin - self.center
        a = ray.direction.dot(ray.direction)
        b = 2.0 * oc.dot(ray.direction)
        c = oc.dot(oc) - self.radius * self.radius
        discriminant = b * b - 4 * a * c

        if discriminant < 0:
            return None

        t = (-b - math.sqrt(discriminant)) / (2.0 * a)
        if t > 0.001:  # Avoid self-intersection
            return t

        t = (-b + math.sqrt(discriminant)) / (2.0 * a)
        if t > 0.001:
            return t

        return None

    def normal_at(self, point: Vec3) -> Vec3:
        return (point - self.center).normalize()


@dataclass
class Light:
    position: Vec3
    color: Vec3
    intensity: float


class Scene:
    def __init__(self):
        self.spheres = []
        self.lights = []
        self.background = Vec3(0.1, 0.1, 0.2)  # Dark blue

    def add_sphere(self, sphere: Sphere):
        self.spheres.append(sphere)

    def add_light(self, light: Light):
        self.lights.append(light)

    def intersect(self, ray: Ray) -> Tuple[Optional[Sphere], float]:
        """Find closest sphere intersection"""
        closest_t = float('inf')
        closest_sphere = None

        for sphere in self.spheres:
            t = sphere.intersect(ray)
            if t is not None and t < closest_t:
                closest_t = t
                closest_sphere = sphere

        return closest_sphere, closest_t

    def trace(self, ray: Ray, depth: int = 0) -> Vec3:
        """Trace a ray and return color"""
        if depth > 3:  # Max recursion depth for reflections
            return self.background

        sphere, t = self.intersect(ray)

        if sphere is None:
            return self.background

        # Hit point and normal
        hit_point = ray.at(t)
        normal = sphere.normal_at(hit_point)
        mat = sphere.material

        # Start with ambient light
        color = mat.color * mat.ambient

        # For each light
        for light in self.lights:
            light_dir = (light.position - hit_point).normalize()

            # Shadow check
            shadow_ray = Ray(hit_point, light_dir)
            shadow_sphere, shadow_t = self.intersect(shadow_ray)
            light_dist = (light.position - hit_point).length()

            if shadow_sphere is not None and shadow_t < light_dist:
                continue  # In shadow

            # Diffuse lighting (Lambertian)
            diff = max(0, normal.dot(light_dir))
            diffuse_color = Vec3(
                mat.color.x * light.color.x,
                mat.color.y * light.color.y,
                mat.color.z * light.color.z
            ) * diff * mat.diffuse * light.intensity

            # Specular lighting (Blinn-Phong)
            view_dir = (ray.origin - hit_point).normalize()
            half_dir = (light_dir + view_dir).normalize()
            spec = max(0, normal.dot(half_dir)) ** mat.shininess
            specular_color = light.color * spec * mat.specular * light.intensity

            color = color + diffuse_color + specular_color

        # Reflections
        if mat.reflectivity > 0 and depth < 3:
            reflect_dir = ray.direction.reflect(normal)
            reflect_ray = Ray(hit_point, reflect_dir)
            reflect_color = self.trace(reflect_ray, depth + 1)
            color = color * (1 - mat.reflectivity) + reflect_color * mat.reflectivity

        return color


def clamp(x, min_val=0, max_val=1):
    return max(min_val, min(max_val, x))


def render(scene: Scene, width: int, height: int) -> list:
    """Render scene to pixel array"""
    aspect = width / height
    fov = 60  # degrees
    fov_rad = math.tan(math.radians(fov / 2))

    camera = Vec3(0, 0, 3)
    pixels = []

    for y in range(height):
        row = []
        for x in range(width):
            # Convert pixel to normalized device coordinates
            px = (2 * (x + 0.5) / width - 1) * aspect * fov_rad
            py = (1 - 2 * (y + 0.5) / height) * fov_rad

            direction = Vec3(px, py, -1).normalize()
            ray = Ray(camera, direction)

            color = scene.trace(ray)

            # Clamp and convert to 0-255
            r = int(clamp(color.x) * 255)
            g = int(clamp(color.y) * 255)
            b = int(clamp(color.z) * 255)
            row.append((r, g, b))

        row_pixels.append(row) if 'row_pixels' in dir() else None
        pixels.append(row)

        # Progress indicator
        if y % 20 == 0:
            print(f"Rendering: {y}/{height} rows...")

    return pixels


def save_ppm(pixels: list, filename: str):
    """Save pixels as PPM image"""
    height = len(pixels)
    width = len(pixels[0])

    with open(filename, 'w') as f:
        f.write(f"P3\n{width} {height}\n255\n")
        for row in pixels:
            for r, g, b in row:
                f.write(f"{r} {g} {b} ")
            f.write("\n")


def create_scene():
    """Create a sample scene"""
    scene = Scene()

    # Materials
    red = Material(
        color=Vec3(0.9, 0.2, 0.2),
        ambient=0.1, diffuse=0.7, specular=0.5,
        shininess=50, reflectivity=0.2
    )

    green = Material(
        color=Vec3(0.2, 0.9, 0.3),
        ambient=0.1, diffuse=0.7, specular=0.3,
        shininess=30, reflectivity=0.1
    )

    blue = Material(
        color=Vec3(0.2, 0.3, 0.9),
        ambient=0.1, diffuse=0.7, specular=0.5,
        shininess=50, reflectivity=0.3
    )

    mirror = Material(
        color=Vec3(0.8, 0.8, 0.9),
        ambient=0.05, diffuse=0.2, specular=0.8,
        shininess=100, reflectivity=0.8
    )

    yellow = Material(
        color=Vec3(0.9, 0.8, 0.2),
        ambient=0.1, diffuse=0.8, specular=0.4,
        shininess=40, reflectivity=0.1
    )

    # Spheres
    scene.add_sphere(Sphere(Vec3(0, 0, -2), 1.0, red))        # Center
    scene.add_sphere(Sphere(Vec3(-2.2, 0, -3), 0.8, blue))    # Left
    scene.add_sphere(Sphere(Vec3(2.2, 0, -3), 0.8, green))    # Right
    scene.add_sphere(Sphere(Vec3(0, -1.5, -2), 0.5, yellow))  # Bottom
    scene.add_sphere(Sphere(Vec3(-1, 1.2, -1.5), 0.4, mirror))  # Top left mirror

    # Floor (large sphere)
    floor = Material(
        color=Vec3(0.5, 0.5, 0.5),
        ambient=0.1, diffuse=0.6, specular=0.2,
        shininess=20, reflectivity=0.3
    )
    scene.add_sphere(Sphere(Vec3(0, -101, -2), 100, floor))

    # Lights
    scene.add_light(Light(Vec3(-5, 5, 5), Vec3(1, 1, 1), 0.8))    # Main light
    scene.add_light(Light(Vec3(5, 3, 2), Vec3(0.8, 0.8, 1), 0.4))  # Fill light

    return scene


def main():
    print("=" * 60)
    print("SIMPLE RAYTRACER")
    print("By Claude, December 21, 2025")
    print("=" * 60)

    # Create scene
    scene = create_scene()

    # Render at different resolutions
    resolutions = [
        (160, 90, "raytracer_preview.ppm"),
        (320, 180, "raytracer_medium.ppm"),
        (640, 360, "raytracer_high.ppm"),
    ]

    output_dir = "C:/Users/pc/Desktop/claude_hq/"

    for width, height, filename in resolutions:
        print(f"\nRendering {width}x{height}...")
        pixels = render(scene, width, height)
        filepath = output_dir + filename
        save_ppm(pixels, filepath)
        print(f"Saved: {filename}")

    # Also create a simple scene for quick ASCII preview
    print("\nASCII Preview (low res):")
    chars = " .:-=+*#%@"
    preview_scene = create_scene()
    for y in range(20):
        line = ""
        for x in range(60):
            px = (2 * (x + 0.5) / 60 - 1) * (60/20) * 0.5
            py = (1 - 2 * (y + 0.5) / 20) * 0.5
            direction = Vec3(px, py, -1).normalize()
            ray = Ray(Vec3(0, 0, 3), direction)
            color = preview_scene.trace(ray)
            brightness = (color.x + color.y + color.z) / 3
            char_idx = int(clamp(brightness) * (len(chars) - 1))
            line += chars[char_idx]
        print(line)

    print("\n" + "=" * 60)
    print("Rendering complete!")
    print("Output files are in PPM format (viewable with GIMP, IrfanView, etc.)")
    print("=" * 60)


if __name__ == "__main__":
    main()
