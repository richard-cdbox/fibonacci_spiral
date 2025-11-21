#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import math
import inkex

"""
Author: Richard Sitányi (richard@cdbox.sk)
File: fibonacci_spiral.py
Version: 1.0
Date: 11/21/2025

"""


class FibonacciSpiral(inkex.EffectExtension):

    def add_arguments(self, pars):
        pars.add_argument("--unit", default="mm", help="Unit (cm, in, pt, pc mm, px)")
        pars.add_argument("--unit_size", type=float, default=10.0, help="Size of one Fibonacci unit (in chosen unit)")
        pars.add_argument("--stroke_width", type=float, default=1.0, help="Stroke width of arcs (in chosen unit)")
        pars.add_argument("--draw_squares_arcs", default="1", help="Draw squares or arcs (1 = Both, 2 = Only squares, 3 = Only arcs)")


    def effect(self):
        unit = self.options.unit
        u = float(self.options.unit_size)
        sw = float(self.options.stroke_width)

        # Page size based on Fibonacci layout
        page_w = (21 + 13) * u
        page_h = 21 * u

        svg = self.document.getroot()
        svg.set("width", f"{page_w}{unit}")
        svg.set("height", f"{page_h}{unit}")
        svg.set("viewBox", f"0 0 {page_w} {page_h}")

        # Document units
        svg.set(inkex.addNS("document-units", "inkscape"), unit)

        # Layers / groups: squares + arcs
        squares_layer = self.ensure_group("squares", "squares")
        arcs_layer = self.ensure_group("arcs", "arcs")

        mode = self.options.draw_squares_arcs

        if mode == "1":
            self.draw_squares(squares_layer, u)
            self.draw_arcs(arcs_layer, u, sw)

        elif mode == "2":
            self.draw_squares(squares_layer, u)

        elif mode == "3":
            self.draw_arcs(arcs_layer, u, sw)


    def ensure_group(self, group_id, label):
        svg = self.document.getroot()
        grp = svg.find(f".//*[@id='{group_id}']")
        if grp is None:
            grp = inkex.Group(id=group_id)
            grp.set(inkex.addNS("groupmode", "inkscape"), "layer")
            grp.set(inkex.addNS("label", "inkscape"), label)
            svg.append(grp)
        return grp


    # SQUARES
    def draw_squares(self, parent, u):
        # Layout in Fibonacci units
        squares = [
            ("square21", 21, 0, 0, "#d7f4d7"),
            ("square13", 13, 21, 0, "#80e5ff"),
            ("square8", 8, 26, 13, "#d5f6ff"),
            ("square5", 5, 21, 16, "#deaa87"),
            ("square3", 3, 21, 13, "#f4e3d7"),
            ("square2", 2, 24, 13, "#87de87"),
            ("square1-2", 1, 25, 15, "#d7f4d7"),
            ("square1", 1, 24, 15, "#80e5ff"),
        ]

        for sid, size, ux, uy, color in squares:
            x = ux * u
            y = uy * u
            s = size * u

            rect = inkex.Rectangle()
            rect.set("x", str(x))
            rect.set("y", str(y))
            rect.set("width", str(s))
            rect.set("height", str(s))
            rect.set("id", sid)
            rect.set(inkex.addNS("label", "inkscape"), sid)
            rect.set("style", f"fill:{color};stroke:none")
            parent.append(rect)

    # ARCS
    def draw_arcs(self, parent, u, sw):
        # Centers in Fibonacci units (based on tvoje SVG /10)
        arcs = [
            ("arc21", 21, 21, 21, 180, 270),
            ("arc13", 13, 21, 13, 270, 0),
            ("arc8", 8, 26, 13, 0, 90),
            ("arc5", 5, 26, 16, 90, 180),
            ("arc3", 3, 24, 16, 180, 270),
            ("arc2", 2, 24, 15, 270, 0),
            ("arc1-2", 1, 25, 15, 0, 90),
            ("arc1", 1, 25, 15, 90, 180),
        ]

        stroke_style = (
            f"fill:none;fill-opacity:1;"
            f"stroke:#000000;stroke-width:{sw};"
            f"stroke-linecap:butt;stroke-dasharray:none;stroke-opacity:1"
        )

        for aid, size, cxu, cyu, a_start_deg, a_end_deg in arcs:
            cx = cxu * u
            cy = cyu * u
            # radius = full size - stroke_width/2
            r = size * u - sw / 2.0

            start_rad = math.radians(a_start_deg)
            end_rad = math.radians(a_end_deg)

            x1 = cx + r * math.cos(start_rad)
            y1 = cy + r * math.sin(start_rad)
            x2 = cx + r * math.cos(end_rad)
            y2 = cy + r * math.sin(end_rad)

            d = f"M {x1},{y1} A {r},{r} 0 0 1 {x2},{y2}"

            path = inkex.PathElement()
            path.set("id", aid)
            path.set(inkex.addNS("label", "inkscape"), aid)
            path.set("d", d)
            path.set("style", stroke_style)

            # sodipodi attrs (Inkscape-like arc)
            path.set(inkex.addNS("type", "sodipodi"), "arc")
            path.set(inkex.addNS("cx", "sodipodi"), str(cx))
            path.set(inkex.addNS("cy", "sodipodi"), str(cy))
            path.set(inkex.addNS("rx", "sodipodi"), str(r))
            path.set(inkex.addNS("ry", "sodipodi"), str(r))
            path.set(inkex.addNS("start", "sodipodi"), str(start_rad))
            path.set(inkex.addNS("end", "sodipodi"), str(end_rad))
            path.set(inkex.addNS("arc-type", "sodipodi"), "arc")
            path.set(inkex.addNS("open", "sodipodi"), "true")

            parent.append(path)


if __name__ == "__main__":
    FibonacciSpiral().run()
