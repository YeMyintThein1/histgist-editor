import cairocffi as cairo, math
def icon(size, path, pad=0.0):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, size, size); c = cairo.Context(s); S = size
    # full-bleed background (safe for round/squircle masks)
    g = cairo.LinearGradient(0, 0, S, S); g.add_color_stop_rgb(0, 0x9b/255, 0x7d/255, 1); g.add_color_stop_rgb(1, 0x5e/255, 0x3f/255, 0xe0/255)
    c.set_source(g); c.paint()
    k = 1 - 2 * pad; ox = S * pad
    def P(x, y): return ox + x * S * k, ox + y * S * k
    # top "overlay box" frame
    x0, y0 = P(0.26, 0.24); x1, y1 = P(0.74, 0.50); r = S * k * 0.04
    c.new_sub_path(); c.arc(x1 - r, y0 + r, r, -math.pi/2, 0); c.arc(x1 - r, y1 - r, r, 0, math.pi/2); c.arc(x0 + r, y1 - r, r, math.pi/2, math.pi); c.arc(x0 + r, y0 + r, r, math.pi, 1.5*math.pi); c.close_path()
    c.set_source_rgba(1, 1, 1, 0.22); c.fill_preserve(); c.set_source_rgb(1, 1, 1); c.set_line_width(S * k * 0.022); c.stroke()
    # play triangle in the box
    a = P(0.455, 0.305); b = P(0.455, 0.435); d = P(0.565, 0.37)
    c.move_to(*a); c.line_to(*b); c.line_to(*d); c.close_path(); c.set_source_rgb(1, 1, 1); c.fill()
    # one-word caption bar
    for (xa, xb, alpha) in [(0.30, 0.70, 1.0)]:
        u0, v0 = P(xa, 0.60); u1, v1 = P(xb, 0.68); rr = (v1 - v0) / 2
        c.new_sub_path(); c.arc(u0 + rr, v0 + rr, rr, math.pi/2, 1.5*math.pi); c.arc(u1 - rr, v0 + rr, rr, -math.pi/2, math.pi/2); c.close_path()
        c.set_source_rgb(0.07, 0.07, 0.08); c.fill()
        u0, v0 = P(xa + 0.05, 0.625); u1, v1 = P(xb - 0.05, 0.655); rr = (v1 - v0) / 2
        c.new_sub_path(); c.arc(u0 + rr, v0 + rr, rr, math.pi/2, 1.5*math.pi); c.arc(u1 - rr, v0 + rr, rr, -math.pi/2, math.pi/2); c.close_path()
        c.set_source_rgb(1, 1, 1); c.fill()
    s.write_to_png(path)
icon(192, "app/icon-192.png"); icon(512, "app/icon-512.png"); icon(512, "app/icon-maskable-512.png", pad=0.1); icon(180, "app/apple-touch-icon.png")
