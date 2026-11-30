"""3D Perspective Camera + Faraday's Copper Helix, Sliding Magnet, Dipole Field Lines & Galvanometer."""

from __future__ import annotations

import math
import numpy as np
from modules.riso_python.press import RisoPress


def make_camera(
    eye: tuple[float, float, float],
    target: tuple[float, float, float],
    flen: float = 1350.0,
    center: tuple[float, float] = (800.0, 450.0),
):
    """Build a 3D -> 2D perspective projection function."""
    e = np.array(eye, dtype=float)
    t = np.array(target, dtype=float)
    fwd = t - e
    fwd /= np.linalg.norm(fwd)
    up = np.array([0.0, 1.0, 0.0])
    right = np.cross(fwd, up)
    right /= np.linalg.norm(right)
    cam_up = np.cross(right, fwd)

    def proj(p: tuple[float, float, float] | np.ndarray) -> tuple[float, float, float]:
        v = np.asarray(p, dtype=float) - e
        z = float(np.dot(v, fwd))
        if z < 0.15:
            z = 0.15
        x = center[0] + flen * float(np.dot(v, right)) / z
        y = center[1] - flen * float(np.dot(v, cam_up)) / z
        return x, y, z

    return proj


def draw_faraday_scene(press: RisoPress, t: float) -> None:
    """Draw 1 frame of Faraday's electromagnetic induction in Risograph style (no text)."""
    # 1. Night-blue risograph ground
    press.fill_polygon([(0, 0), (1600, 0), (1600, 900), (0, 900)], {"blue": 0.92}, knockout=False)
    # Soft radial navy vignette
    press.fill_polygon([(0, 0), (1600, 0), (1600, 320), (0, 260)], {"navy.s": 0.65}, knockout=False)
    press.fill_polygon([(0, 680), (1600, 640), (1600, 900), (0, 900)], {"navy.s": 0.72}, knockout=False)

    # Magnet oscillates smoothly along x-axis into and out of the copper coil
    omega = 2.0 * math.pi / 3.0  # 3s full cycle -> peak velocity when passing coil center
    mag_cx = 1.9 * math.cos(omega * t)
    mag_vel = -1.9 * omega * math.sin(omega * t)
    induction = min(1.0, abs(mag_vel) / 3.8)  # 0 when magnet stops at extremes!

    # Subtle 3D camera orbit
    cam_x = -2.2 + 0.6 * math.sin(0.5 * t)
    cam_y = 2.6 + 0.25 * math.cos(0.4 * t)
    proj = make_camera(eye=(cam_x, cam_y, 12.5), target=(0.0, 0.0, 0.0), flen=1450.0, center=(760.0, 470.0))

    # 2. Copper Helix Points (7 turns, x from -2.6 to +2.6)
    turns = 7
    n_pts = 280
    a_vals = np.linspace(0.0, turns * 2.0 * math.pi, n_pts)
    r_coil = 1.45
    helix_pts = []
    for a in a_vals:
        hx = -2.6 + (a / (turns * 2.0 * math.pi)) * 5.2
        hy = r_coil * math.sin(a)
        hz = r_coil * math.cos(a)
        px, py, pz = proj((hx, hy, hz))
        helix_pts.append((px, py, hz))

    # Split into back half (hz <= 0) and front half (hz > 0) for true 3D occlusion
    def draw_coil_half(front: bool) -> None:
        seg: list[tuple[float, float]] = []
        for px, py, hz in helix_pts:
            if (hz > 0) == front:
                seg.append((px, py))
            else:
                if len(seg) > 1:
                    press.stroke_polyline(seg, 18.0, {"yellow.s": 0.85, "pink.s": 0.65, "navy.s": 0.25}, knockout=True)
                    press.stroke_polyline(seg, 7.0, {"yellow": 0.95}, knockout=False)
                seg = []
        if len(seg) > 1:
            press.stroke_polyline(seg, 18.0, {"yellow.s": 0.85, "pink.s": 0.65, "navy.s": 0.25}, knockout=True)
            press.stroke_polyline(seg, 7.0, {"yellow": 0.95}, knockout=False)

    # Draw back half of copper coil first
    draw_coil_half(front=False)

    # 3. Magnetic Dipole Field Lines (r = L * sin^2(theta)) around sliding magnet
    for L in (1.7, 2.5, 3.4):
        for sign in (-1.0, 1.0):
            thetas = np.linspace(0.18, math.pi - 0.18, 42)
            loop_pts: list[tuple[float, float]] = []
            for th in thetas:
                rr = L * (math.sin(th) ** 2)
                fx = mag_cx + rr * math.cos(th)
                fy = sign * rr * math.sin(th)
                px, py, _ = proj((fx, fy, 0.0))
                loop_pts.append((px, py))
            spec = {"yellow": 0.35 + 0.6 * induction, "pink.s": 0.25 + 0.55 * induction}
            press.stroke_polyline(loop_pts, 3.0 + 3.0 * induction, spec)

    # 4. Cylindrical Bar Magnet (N = pink, S = navy)
    mag_half_len = 1.4
    mag_r = 0.52
    for half_idx, (x0, x1, spec) in enumerate([
        (mag_cx - mag_half_len, mag_cx, {"navy": 0.9, "blue.s": 0.4}),
        (mag_cx, mag_cx + mag_half_len, {"pink": 0.95, "yellow.s": 0.35}),
    ]):
        # Approximate cylinder side as projected quad
        top_l = proj((x0, mag_r, 0.0))[:2]
        top_r = proj((x1, mag_r, 0.0))[:2]
        bot_r = proj((x1, -mag_r, 0.0))[:2]
        bot_l = proj((x0, -mag_r, 0.0))[:2]
        press.fill_polygon([top_l, top_r, bot_r, bot_l], spec, knockout=True)

    # Draw front half of copper coil over the magnet & dipole lines!
    draw_coil_half(front=True)

    # 5. Galvanometer Dial (top-right) — needle deflects proportionally to signed velocity!
    dial_cx, dial_cy, dial_r = 1320.0, 210.0, 115.0
    circle_pts = [
        (dial_cx + dial_r * math.cos(a), dial_cy + dial_r * math.sin(a))
        for a in np.linspace(0, 2 * math.pi, 48)
    ]
    press.fill_polygon(circle_pts, {"yellow": 0.95}, knockout=True)
    inner_pts = [
        (dial_cx + (dial_r - 12) * math.cos(a), dial_cy + (dial_r - 12) * math.sin(a))
        for a in np.linspace(0, 2 * math.pi, 48)
    ]
    press.fill_polygon(inner_pts, {"navy": 0.95}, knockout=True)

    # Wire leads from coil ends to galvanometer
    lead_l = proj((-2.6, -r_coil, 0.0))[:2]
    lead_r = proj((2.6, -r_coil, 0.0))[:2]
    press.stroke_polyline([lead_l, (lead_l[0], 740), (1320, 740), (1320, dial_cy + dial_r)], 5.0, {"yellow": 0.9})
    press.stroke_polyline([lead_r, (lead_r[0], 700), (1260, 700), (1260, dial_cy + dial_r)], 5.0, {"pink": 0.9})

    # Needle angle (-50 deg to +50 deg based on mag_vel; 0 deg straight up when still)
    needle_angle = -math.pi / 2.0 + (mag_vel / 3.8) * (math.pi / 3.5)
    nx = dial_cx + (dial_r - 22) * math.cos(needle_angle)
    ny = dial_cy + (dial_r - 22) * math.sin(needle_angle)
    press.stroke_polyline([(dial_cx, dial_cy), (nx, ny)], 7.0, {"pink": 1.0, "yellow": 0.5})
