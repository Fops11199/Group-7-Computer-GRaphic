"""
ellipses.py
COME5101 Computer Graphics Systems - Task 2: Midpoint Ellipse Algorithm, Circles & Atom Drawing
Authors: Mbuh Blaise Khan & Mohammed
"""

from ellipse_adapter import rotation_about_point_matrix, transform_points


def generate_ellipse_points(xc, yc, rx, ry, trace=False):
    """
    Computes all pixel coordinates on the boundary of an ellipse centered at (xc, yc)
    with horizontal radius rx and vertical radius ry using the Midpoint Ellipse Algorithm.

    Returns:
        points (list[tuple[int, int]]): All 4-way symmetric boundary pixel coordinates.
        log (dict): Step-by-step decision parameters and first-quadrant points for verification.
    """
    rx = int(rx)
    ry = int(ry)
    xc = int(xc)
    yc = int(yc)

    points = set()
    region1_steps = []
    region2_steps = []

    def plot_4_way(x, y):
        sym_pts = [
            (xc + x, yc + y),
            (xc - x, yc + y),
            (xc + x, yc - y),
            (xc - x, yc - y),
        ]
        for pt in sym_pts:
            points.add(pt)

    # Initial point in Quadrant 1
    x = 0
    y = ry
    plot_4_way(x, y)

    rx2 = rx * rx
    ry2 = ry * ry
    two_rx2 = 2 * rx2
    two_ry2 = 2 * ry2

    # ---------------- REGION 1 (|slope| < 1) ----------------
    # Initial decision parameter: p1_0 = ry^2 - rx^2 * ry + 0.25 * rx^2
    p1 = ry2 - (rx2 * ry) + (0.25 * rx2)
    dx = two_ry2 * x
    dy = two_rx2 * y

    if trace:
        region1_steps.append({
            "step": 0, "x": x, "y": y, "p1": p1, "dx": dx, "dy": dy, "note": "Initial point (0, ry)"
        })

    step_idx = 1
    while dx < dy:
        x += 1
        dx += two_ry2
        if p1 < 0:
            p1_used = p1
            p1 = p1 + dx + ry2
        else:
            p1_used = p1
            y -= 1
            dy -= two_rx2
            p1 = p1 + dx - dy + ry2

        plot_4_way(x, y)
        if trace:
            region1_steps.append({
                "step": step_idx, "x": x, "y": y, "p1_before": p1_used, "p1_after": p1, "dx": dx, "dy": dy
            })
        step_idx += 1

    # ---------------- REGION 2 (|slope| >= 1) ----------------
    # Initial decision parameter: p2_0 = ry^2 * (x + 0.5)^2 + rx^2 * (y - 1)^2 - rx^2 * ry^2
    p2 = (ry2 * ((x + 0.5) ** 2)) + (rx2 * ((y - 1) ** 2)) - (rx2 * ry2)

    step_idx = 1
    while y > 0:
        y -= 1
        dy -= two_rx2
        if p2 > 0:
            p2_used = p2
            p2 = p2 + rx2 - dy
        else:
            p2_used = p2
            x += 1
            dx += two_ry2
            p2 = p2 + dx - dy + rx2

        plot_4_way(x, y)
        if trace:
            region2_steps.append({
                "step": step_idx, "x": x, "y": y, "p2_before": p2_used, "p2_after": p2, "dx": dx, "dy": dy
            })
        step_idx += 1

    log = {
        "p1_initial": ry2 - (rx2 * ry) + (0.25 * rx2),
        "region1": region1_steps,
        "region2": region2_steps,
    }
    return list(points), log


def draw_ellipse(canvas, xc, yc, rx, ry, colour=(0, 0, 0), rotation_deg=0.0):
    """
    Draws an ellipse on the given canvas, optionally rotated by rotation_deg
    around its center (xc, yc) using homogeneous transformation matrices.
    """
    pts, log = generate_ellipse_points(xc, yc, rx, ry, trace=False)
    if rotation_deg != 0.0:
        rot_mat = rotation_about_point_matrix(rotation_deg, xc, yc)
        pts = transform_points(pts, rot_mat)

    for px, py in pts:
        canvas.set_pixel(px, py, colour)
    return pts


def draw_circle(canvas, xc, yc, r, colour=(0, 0, 0), filled=False):
    """
    Draws a circle as a special case of the midpoint ellipse algorithm where rx = ry = r.
    If filled=True, fills horizontal spans between symmetric x-extents for each scanline y.
    """
    pts, _ = generate_ellipse_points(xc, yc, r, r, trace=False)
    if not filled:
        for px, py in pts:
            canvas.set_pixel(px, py, colour)
    else:
        # Group boundary points by y-coordinate and fill horizontal spans
        by_y = {}
        for px, py in pts:
            by_y.setdefault(py, []).append(px)
        for py, xs in by_y.items():
            x_min, x_max = min(xs), max(xs)
            for px in range(x_min, x_max + 1):
                canvas.set_pixel(px, py, colour)
    return pts


def draw_atom(canvas, xc, yc, rx=180, ry=65, nucleus_r=26):
    """
    Draws an 'atom' illustration:
      - Three orbital ellipses rotated by 0 deg, 60 deg, and 120 deg about (xc, yc)
      - A filled central circle representing the atomic nucleus
    """
    orbit_configs = [
        (0.0,   (25, 118, 210)),   # Blue orbit at 0 deg
        (60.0,  (0, 150, 136)),    # Teal orbit at 60 deg
        (120.0, (123, 31, 162)),   # Purple orbit at 120 deg
    ]
    for angle, colour in orbit_configs:
        draw_ellipse(canvas, xc, yc, rx, ry, colour=colour, rotation_deg=angle)

    # Draw central filled nucleus
    draw_circle(canvas, xc, yc, nucleus_r, colour=(211, 47, 47), filled=True)
    # Draw crisp dark outline around the nucleus
    draw_circle(canvas, xc, yc, nucleus_r, colour=(120, 20, 20), filled=False)
