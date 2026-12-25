#!/usr/bin/env python3
"""Independent verification of GHOST-01 (Epistemics Lab, commit 963b504da527e575d9f75824d0f5a5f19b32bbae).

Reads frozen files directly from git without touching the repo or using replay.py.
Computes:
  1. All 15 five-year rates from counts.json (and compares to README table).
  2. Independent point-in-polygon geometry (winding number + ray casting + explicit boundary check)
     for original.svg and gap.svg against centers.csv.
  3. Exhaustive integer shift sensitivity for dx, dy in [-3, 3]^2 (all 49 shifts), checking
     boundary-included vs boundary-excluded conventions separately, and also recording
     minimum Euclidean distance from each of the 67 points to the gap.svg polygon boundary.
"""

from __future__ import annotations

import csv
import io
import json
import math
import re
import subprocess
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
from pathlib import Path
from xml.etree import ElementTree as ET

REPO = str(Path(__file__).resolve().parents[2])
COMMIT = "963b504da527e575d9f75824d0f5a5f19b32bbae"
OUT_DIR = Path(__file__).resolve().parent


def git_show(relpath: str) -> str:
    return subprocess.check_output(
        ["git", "-C", REPO, "show", f"{COMMIT}:{relpath}"],
        text=True,
    )


def parse_svg_polygon(svg_text: str) -> list[tuple[int, int]]:
    """Parse an SVG path consisting only of M, L, and Z commands with integer coordinates."""
    root = ET.fromstring(svg_text)
    paths = [el for el in root.iter() if el.tag.endswith("path")]
    if len(paths) != 1:
        raise ValueError(f"Expected 1 <path>, found {len(paths)}")
    d = paths[0].attrib["d"]
    tokens = re.findall(r"[A-Za-z]|-?\d+(?:\.\d+)?", d)
    pts: list[tuple[int, int]] = []
    cmd = None
    i = 0
    while i < len(tokens):
        tok = tokens[i]
        if tok.isalpha():
            cmd = tok
            i += 1
            if cmd in ("Z", "z"):
                continue
        else:
            if cmd not in ("M", "L"):
                raise ValueError(f"Unexpected SVG command {cmd!r}")
            x = int(tok)
            y = int(tokens[i + 1])
            pts.append((x, y))
            i += 2
            if cmd == "M":
                cmd = "L"  # subsequent coordinate pairs after M are implicit L
    if pts and pts[0] == pts[-1]:
        pts.pop()
    return pts


def check_polygon_simple(poly: list[tuple[int, int]]) -> dict:
    """Verify polygon properties: vertex count, signed area, self-intersections."""
    n = len(poly)
    area2 = 0
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        area2 += x1 * y2 - x2 * y1

    def orient(a, b, c):
        return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])

    def on_seg(a, b, p):
        return (
            orient(a, b, p) == 0
            and min(a[0], b[0]) <= p[0] <= max(a[0], b[0])
            and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])
        )

    def seg_intersect(a, b, c, d):
        o1, o2, o3, o4 = orient(a, b, c), orient(a, b, d), orient(c, d, a), orient(c, d, b)
        if (o1 > 0) != (o2 > 0) and (o3 > 0) != (o4 > 0) and o1 != 0 and o2 != 0 and o3 != 0 and o4 != 0:
            return True
        return on_seg(a, b, c) or on_seg(a, b, d) or on_seg(c, d, a) or on_seg(c, d, b)

    self_intersections = []
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        for j in range(i + 2, n):
            if i == 0 and j == n - 1:
                continue
            c, d = poly[j], poly[(j + 1) % n]
            if seg_intersect(a, b, c, d):
                self_intersections.append((i, j))
    return {
        "n_vertices": n,
        "area_px2": abs(area2) / 2.0,
        "orientation": "CW_screen_y_down" if area2 > 0 else "CCW_screen_y_down",
        "self_intersections": self_intersections,
    }


def point_on_segment(px: int, py: int, a: tuple[int, int], b: tuple[int, int]) -> bool:
    cross = (b[0] - a[0]) * (py - a[1]) - (b[1] - a[1]) * (px - a[0])
    if cross != 0:
        return False
    return min(a[0], b[0]) <= px <= max(a[0], b[0]) and min(a[1], b[1]) <= py <= max(a[1], b[1])


def classify_point_exact(px: int, py: int, poly: list[tuple[int, int]]) -> str:
    """Exact integer arithmetic winding-number classifier returning 'boundary', 'inside', or 'outside'."""
    n = len(poly)
    for i in range(n):
        if point_on_segment(px, py, poly[i], poly[(i + 1) % n]):
            return "boundary"

    # Winding number (exact integer cross products)
    wn = 0
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        if y1 <= py:
            if y2 > py:  # upward crossing
                if (x2 - x1) * (py - y1) - (px - x1) * (y2 - y1) > 0:
                    wn += 1
        else:
            if y2 <= py:  # downward crossing
                if (x2 - x1) * (py - y1) - (px - x1) * (y2 - y1) < 0:
                    wn -= 1

    # Cross-check with exact Fraction ray-casting (positive +x ray)
    crossings = 0
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        if (y1 > py) != (y2 > py):
            x_int = Fraction(x1) + Fraction((x2 - x1) * (py - y1), y2 - y1)
            if Fraction(px) < x_int:
                crossings += 1
    ray_in = (crossings % 2) == 1
    wn_in = wn != 0
    if ray_in != wn_in:
        raise RuntimeError(f"Classifier mismatch at ({px}, {py}): wn={wn}, crossings={crossings}")
    return "inside" if wn_in else "outside"


def min_dist_to_polygon_edges(px: int, py: int, poly: list[tuple[int, int]]) -> float:
    best = float("inf")
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        dx, dy = x2 - x1, y2 - y1
        seg_len2 = dx * dx + dy * dy
        if seg_len2 == 0:
            d = math.hypot(px - x1, py - y1)
        else:
            t = max(0.0, min(1.0, ((px - x1) * dx + (py - y1) * dy) / seg_len2))
            proj_x = x1 + t * dx
            proj_y = y1 + t * dy
            d = math.hypot(px - proj_x, py - proj_y)
        if d < best:
            best = d
    return best


def verify_rates() -> dict:
    counts = json.loads(git_show("ghost/counts.json"))
    all_c = counts["all"]["counts"]
    tit_c = counts["titles"]["counts"]
    years = [str(y) for y in range(1950, 2025)]
    assert set(all_c.keys()) == set(years), "Missing/extra years in all"
    assert set(tit_c.keys()) == set(years), "Missing/extra years in titles"

    bins = []
    total_titles = 0
    total_all = 0
    for start in range(1950, 2025, 5):
        end = start + 4
        m = sum(tit_c[str(y)] for y in range(start, start + 5))
        n = sum(all_c[str(y)] for y in range(start, start + 5))
        total_titles += m
        total_all += n
        rate_exact = Decimal(m * 1_000_000) / Decimal(n)
        rate_half_up = float(rate_exact.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
        rate_py_round = round(1e6 * m / n, 2)
        bins.append(
            {
                "bin": f"{start}-{end}",
                "start": start,
                "end": end,
                "matching_works": m,
                "indexed_works": n,
                "rate_per_million_full": float(rate_exact),
                "rate_per_million_round_half_up": rate_half_up,
                "rate_per_million_py_round": rate_py_round,
            }
        )

    # Also compute single-year min/max for context on post-hoc bin selection
    annual = []
    for y in range(1950, 2025):
        m = tit_c[str(y)]
        n = all_c[str(y)]
        annual.append({"year": y, "matching": m, "all": n, "per_million": round(1e6 * m / n, 2)})

    # Check alternative 5-year bin alignments (offsets 0..4 from 1950)
    alt_alignments = {}
    for offset in range(5):
        abins = []
        s = 1950 + offset
        while s + 4 <= 2024:
            m = sum(tit_c[str(y)] for y in range(s, s + 5))
            n = sum(all_c[str(y)] for y in range(s, s + 5))
            abins.append({"bin": f"{s}-{s+4}", "m": m, "n": n, "rate": round(1e6 * m / n, 2)})
            s += 5
        pk = max(abins, key=lambda b: b["rate"])
        tr = min(abins, key=lambda b: b["rate"])
        alt_alignments[f"offset_{offset}"] = {
            "n_bins": len(abins),
            "peak": pk,
            "trough": tr,
            "peak_to_trough_ratio": round(pk["rate"] / tr["rate"], 2),
            "last_bin": abins[-1],
            "peak_to_last_ratio": round(pk["rate"] / abins[-1]["rate"], 2),
        }

    peak_bin = max(bins, key=lambda b: b["rate_per_million_full"])
    trough_bin = min(bins, key=lambda b: b["rate_per_million_full"])
    return {
        "total_titles_1950_2024": total_titles,
        "total_all_1950_2024": total_all,
        "overall_per_million": round(1e6 * total_titles / total_all, 2),
        "bins": bins,
        "peak_bin": peak_bin,
        "trough_bin": trough_bin,
        "annual_peak": max(annual, key=lambda r: r["per_million"]),
        "annual_trough": min(annual, key=lambda r: r["per_million"]),
        "alt_alignments": alt_alignments,
        "observed_all": counts["all"]["observed"],
        "observed_titles": counts["titles"]["observed"],
        "url_all": counts["all"]["url"],
        "url_titles": counts["titles"]["url"],
    }


def verify_geometry() -> dict:
    orig_poly = parse_svg_polygon(git_show("ghost/original.svg"))
    gap_poly = parse_svg_polygon(git_show("ghost/gap.svg"))
    rows = list(csv.DictReader(io.StringIO(git_show("ghost/centers.csv"))))

    orig_info = check_polygon_simple(orig_poly)
    gap_info = check_polygon_simple(gap_poly)

    # Check unshifted classification
    unshifted = []
    boundary_hits_unshifted_orig = []
    boundary_hits_unshifted_gap = []
    csv_mismatches = []
    for r in rows:
        lid = int(r["local_id"])
        x, y = int(r["x_px"]), int(r["y_px"])
        c_orig = classify_point_exact(x, y, orig_poly)
        c_gap = classify_point_exact(x, y, gap_poly)
        if c_orig == "boundary":
            boundary_hits_unshifted_orig.append((lid, x, y))
        if c_gap == "boundary":
            boundary_hits_unshifted_gap.append((lid, x, y))
        expected = r["revised_cutout"]
        if (c_gap == "inside") != (expected == "retained"):
            csv_mismatches.append((lid, x, y, c_gap, expected))
        unshifted.append(
            {
                "local_id": lid,
                "x": x,
                "y": y,
                "inferred_broad_field": r["inferred_broad_field"],
                "location_hint_only": r["location_hint_only"],
                "csv_status": expected,
                "orig_class": c_orig,
                "gap_class": c_gap,
                "dist_to_orig_edge": round(min_dist_to_polygon_edges(x, y, orig_poly), 4),
                "dist_to_gap_edge": round(min_dist_to_polygon_edges(x, y, gap_poly), 4),
            }
        )

    # Shift sensitivity: dx, dy in [-3, 3]
    # Note: shifting polygon by (+dx, +dy) is equivalent to testing point at (x - dx, y - dy);
    # because [-3, 3] is symmetric around 0, the set of 49 shifts is identical either way.
    # Let's check BOTH boundary conventions:
    #   conv_in:  boundary counts as inside
    #   conv_out: boundary counts as outside
    #   conv_ray: replay.py's half-open ray casting (horizontal ray +x, a[1]>y != b[1]>y, strict x < x_int)
    def ray_replay_equiv(px: int, py: int, poly: list[tuple[int, int]]) -> bool:
        crossings = 0
        n = len(poly)
        for i in range(n):
            a, b = poly[i], poly[(i + 1) % n]
            if (a[1] > py) != (b[1] > py):
                x_int = Fraction(a[0]) + Fraction((b[0] - a[0]) * (py - a[1]), b[1] - a[1])
                if Fraction(px) < x_int:
                    crossings += 1
        return (crossings % 2) == 1

    shift_results = {}
    for poly_name, poly in [("gap.svg", gap_poly), ("original.svg", orig_poly)]:
        per_point = []
        boundary_events = []
        sensitive_boundary_in = []
        sensitive_boundary_out = []
        sensitive_ray_exact = []
        per_shift_changes = {}

        for dx in range(-3, 4):
            for dy in range(-3, 4):
                changed_in = []
                changed_out = []
                for p in unshifted:
                    base_cls = p["gap_class"] if poly_name == "gap.svg" else p["orig_class"]
                    sh_cls = classify_point_exact(p["x"] + dx, p["y"] + dy, poly)
                    if (sh_cls in ("inside", "boundary")) != (base_cls in ("inside", "boundary")):
                        changed_in.append(p["local_id"])
                    if (sh_cls == "inside") != (base_cls == "inside"):
                        changed_out.append(p["local_id"])
                per_shift_changes[f"{dx:+d},{dy:+d}"] = {
                    "changed_boundary_in": changed_in,
                    "changed_boundary_out": changed_out,
                }

        for p in unshifted:
            lid, x, y = p["local_id"], p["x"], p["y"]
            base_cls = p["gap_class"] if poly_name == "gap.svg" else p["orig_class"]
            states_raw = set()
            states_bin = set()
            states_bout = set()
            states_ray = set()
            shifts_that_flip_bin = []
            shifts_that_flip_bout = []
            shifts_on_boundary = []
            for dx in range(-3, 4):
                for dy in range(-3, 4):
                    cls = classify_point_exact(x + dx, y + dy, poly)
                    states_raw.add(cls)
                    in_b = cls in ("inside", "boundary")
                    out_b = cls == "inside"
                    r_in = ray_replay_equiv(x + dx, y + dy, poly)
                    states_bin.add(in_b)
                    states_bout.add(out_b)
                    states_ray.add(r_in)
                    if cls == "boundary":
                        shifts_on_boundary.append((dx, dy))
                        boundary_events.append(
                            {
                                "local_id": lid,
                                "x": x,
                                "y": y,
                                "dx": dx,
                                "dy": dy,
                                "shifted": (x + dx, y + dy),
                                "base_class": base_cls,
                                "ray_replay_val": r_in,
                            }
                        )
                    if in_b != (base_cls in ("inside", "boundary")):
                        shifts_that_flip_bin.append((dx, dy))
                    if out_b != (base_cls == "inside"):
                        shifts_that_flip_bout.append((dx, dy))

            if len(states_bin) > 1:
                sensitive_boundary_in.append(lid)
            if len(states_bout) > 1:
                sensitive_boundary_out.append(lid)
            if len(states_ray) > 1:
                sensitive_ray_exact.append(lid)

            if len(states_raw) > 1 or shifts_on_boundary:
                per_point.append(
                    {
                        "local_id": lid,
                        "x": x,
                        "y": y,
                        "base_class": base_cls,
                        "csv_status": p["csv_status"],
                        "dist_to_edge": p["dist_to_gap_edge"] if poly_name == "gap.svg" else p["dist_to_orig_edge"],
                        "states_seen": sorted(states_raw),
                        "n_shifts_flip_boundary_in": len(shifts_that_flip_bin),
                        "n_shifts_flip_boundary_out": len(shifts_that_flip_bout),
                        "shifts_on_boundary": shifts_on_boundary,
                    }
                )

        max_single_shift_in = max(len(v["changed_boundary_in"]) for v in per_shift_changes.values())
        max_single_shift_out = max(len(v["changed_boundary_out"]) for v in per_shift_changes.values())

        shift_results[poly_name] = {
            "n_sensitive_boundary_in": len(sensitive_boundary_in),
            "sensitive_ids_boundary_in": sensitive_boundary_in,
            "n_sensitive_boundary_out": len(sensitive_boundary_out),
            "sensitive_ids_boundary_out": sensitive_boundary_out,
            "n_sensitive_ray_exact": len(sensitive_ray_exact),
            "sensitive_ids_ray_exact": sensitive_ray_exact,
            "boundary_events": boundary_events,
            "max_points_changed_in_one_shift_boundary_in": max_single_shift_in,
            "max_points_changed_in_one_shift_boundary_out": max_single_shift_out,
            "details": per_point,
        }

    # Check if any point is sensitive for Euclidean shift <= 3 vs L_inf <= 3
    euclid_sensitive_gap = []
    for p in unshifted:
        lid, x, y = p["local_id"], p["x"], p["y"]
        base_in = p["gap_class"] == "inside"
        flipped = False
        for dx in range(-3, 4):
            for dy in range(-3, 4):
                if dx * dx + dy * dy <= 9:
                    if (classify_point_exact(x + dx, y + dy, gap_poly) == "inside") != base_in:
                        flipped = True
                        break
            if flipped:
                break
        if flipped:
            euclid_sensitive_gap.append(lid)

    # Also check how close any excluded point is to gap.svg boundary, and whether
    # any point changes sides specifically across the cutout edges (gap edges not in orig)
    orig_edges = {(orig_poly[i], orig_poly[(i + 1) % len(orig_poly)]) for i in range(len(orig_poly))}
    gap_only_edges = [
        (gap_poly[i], gap_poly[(i + 1) % len(gap_poly)])
        for i in range(len(gap_poly))
        if (gap_poly[i], gap_poly[(i + 1) % len(gap_poly)]) not in orig_edges
    ]

    def dist_to_edges(px: int, py: int, edges: list[tuple[tuple[int, int], tuple[int, int]]]) -> float:
        best = float("inf")
        for (x1, y1), (x2, y2) in edges:
            dx, dy = x2 - x1, y2 - y1
            seg_len2 = dx * dx + dy * dy
            t = 0.0 if seg_len2 == 0 else max(0.0, min(1.0, ((px - x1) * dx + (py - y1) * dy) / seg_len2))
            d = math.hypot(px - (x1 + t * dx), py - (y1 + t * dy))
            if d < best:
                best = d
        return best

    closest_to_cutout = sorted(
        [
            {
                "local_id": p["local_id"],
                "x": p["x"],
                "y": p["y"],
                "gap_class": p["gap_class"],
                "dist_to_cutout": round(dist_to_edges(p["x"], p["y"], gap_only_edges), 3),
                "dist_to_gap_edge": p["dist_to_gap_edge"],
            }
            for p in unshifted
        ],
        key=lambda d: d["dist_to_cutout"],
    )[:10]

    return {
        "n_points": len(rows),
        "n_unique_coords": len({(p["x"], p["y"]) for p in unshifted}),
        "original_polygon": orig_info,
        "gap_polygon": gap_info,
        "unshifted_orig_counts": {
            cls: sum(1 for p in unshifted if p["orig_class"] == cls)
            for cls in ("inside", "outside", "boundary")
        },
        "unshifted_gap_counts": {
            cls: sum(1 for p in unshifted if p["gap_class"] == cls)
            for cls in ("inside", "outside", "boundary")
        },
        "boundary_hits_unshifted_orig": boundary_hits_unshifted_orig,
        "boundary_hits_unshifted_gap": boundary_hits_unshifted_gap,
        "csv_mismatches": csv_mismatches,
        "shift_sensitivity": shift_results,
        "euclid_r3_sensitive_gap_ids": euclid_sensitive_gap,
        "n_gap_only_edges": len(gap_only_edges),
        "closest_10_to_cutout": closest_to_cutout,
        "closest_15_to_gap_edge": sorted(unshifted, key=lambda p: p["dist_to_gap_edge"])[:15],
        "closest_10_to_orig_edge": sorted(unshifted, key=lambda p: p["dist_to_orig_edge"])[:10],
    }


def main():
    results = {
        "rates": verify_rates(),
        "geometry": verify_geometry(),
    }
    out_path = OUT_DIR / "verify_results.json"
    out_path.write_text(json.dumps(results, indent=2) + "\n")
    print("Wrote", out_path)
    print("\n--- FIVE-YEAR RATES ---")
    for b in results["rates"]["bins"]:
        print(
            f"{b['bin']}: matches={b['matching_works']:5d}, all={b['indexed_works']:10d}, "
            f"per_M={b['rate_per_million_round_half_up']:6.2f} (py_round={b['rate_per_million_py_round']:6.2f}, full={b['rate_per_million_full']:.6f})"
        )
    print("Peak bin:", results["rates"]["peak_bin"]["bin"], results["rates"]["peak_bin"]["rate_per_million_round_half_up"])
    print("Trough bin:", results["rates"]["trough_bin"]["bin"], results["rates"]["trough_bin"]["rate_per_million_round_half_up"])
    print("Annual peak:", results["rates"]["annual_peak"])
    print("Annual trough:", results["rates"]["annual_trough"])

    g = results["geometry"]
    print("\n--- GEOMETRY ---")
    print("Points:", g["n_points"], "unique:", g["n_unique_coords"])
    print("original.svg:", g["original_polygon"])
    print("gap.svg:", g["gap_polygon"])
    print("Unshifted orig:", g["unshifted_orig_counts"])
    print("Unshifted gap:", g["unshifted_gap_counts"])
    print("CSV mismatches:", g["csv_mismatches"])
    for pname, sr in g["shift_sensitivity"].items():
        print(f"\nShift sensitivity [{pname}] (L_inf <= 3, 49 shifts):")
        print("  boundary=inside :", sr["n_sensitive_boundary_in"], sr["sensitive_ids_boundary_in"])
        print("  boundary=outside:", sr["n_sensitive_boundary_out"], sr["sensitive_ids_boundary_out"])
        print("  ray_exact       :", sr["n_sensitive_ray_exact"], sr["sensitive_ids_ray_exact"])
        print("  boundary events :", len(sr["boundary_events"]), sr["boundary_events"])
        print("  max in one shift (b_in/b_out):", sr["max_points_changed_in_one_shift_boundary_in"], sr["max_points_changed_in_one_shift_boundary_out"])
        for d in sr["details"]:
            print("   ", d)
    print("\nEuclidean r<=3 sensitive on gap.svg:", len(g["euclid_r3_sensitive_gap_ids"]), g["euclid_r3_sensitive_gap_ids"])


if __name__ == "__main__":
    main()
