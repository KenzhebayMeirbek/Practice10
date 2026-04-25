import pygame
import sys

WHITE      = (255, 255, 255)
BLACK      = (0,   0,   0)
GRAY       = (200, 200, 200)
DARK_GRAY  = (100, 100, 100)
LIGHT_GRAY = (230, 230, 230)

PALETTE = [
    (0,   0,   0),   
    (255, 255, 255),  
    (200, 0,   0),   
    (0,   160, 0),    
    (0,   80,  200), 
    (255, 200, 0),   
    (255, 120, 0),   
    (160, 0,   200), 
    (0,   200, 200), 
    (255, 100, 150), 
    (120, 80,  40),  
    (0,   100, 0),   
]

TOOLBAR_H = 60
CANVAS_TOP = TOOLBAR_H
WIN_W, WIN_H = 800, 600

TOOLS = ["brush", "rect", "circle", "eraser"]

def draw_toolbar(screen, font, current_tool, current_color, radius):
    pygame.draw.rect(screen, LIGHT_GRAY, (0, 0, WIN_W, TOOLBAR_H))
    pygame.draw.line(screen, DARK_GRAY, (0, TOOLBAR_H - 1), (WIN_W, TOOLBAR_H - 1), 2)

    labels = {"brush": "Brush", "rect": "Rect", "circle": "Circle", "eraser": "Eraser"}
    icons  = {"brush": "✏", "rect": "▭", "circle": "○", "eraser": "⬜"}
    btn_w, btn_h = 72, 40
    start_x = 8
    btn_y = 10

    for i, tool in enumerate(TOOLS):
        x = start_x + i * (btn_w + 5)
        rect = pygame.Rect(x, btn_y, btn_w, btn_h)
        is_active = (tool == current_tool)
        bg = (80, 130, 220) if is_active else WHITE
        fg = WHITE if is_active else BLACK
        pygame.draw.rect(screen, bg, rect, border_radius=6)
        pygame.draw.rect(screen, DARK_GRAY, rect, 1, border_radius=6)
        lbl = font.render(labels[tool], True, fg)
        screen.blit(lbl, (x + (btn_w - lbl.get_width()) // 2,
                          btn_y + (btn_h - lbl.get_height()) // 2))

    pal_x = start_x + len(TOOLS) * (btn_w + 5) + 10
    swatch = 24
    gap = 3
    py = TOOLBAR_H // 2 - swatch // 2
    for j, col in enumerate(PALETTE):
        cx = pal_x + j * (swatch + gap)
        r = pygame.Rect(cx, py, swatch, swatch)
        pygame.draw.rect(screen, col, r)
        if col == current_color:
            pygame.draw.rect(screen, BLACK, r, 2)
            pygame.draw.rect(screen, WHITE, r.inflate(-4, -4), 1)
        else:
            pygame.draw.rect(screen, DARK_GRAY, r, 1)

    si_x = WIN_W - 80
    si_y = TOOLBAR_H // 2
    pygame.draw.circle(screen, current_color, (si_x, si_y), min(radius, 25))
    pygame.draw.circle(screen, DARK_GRAY, (si_x, si_y), min(radius, 25), 1)
    size_txt = font.render(f"sz:{radius}", True, BLACK)
    screen.blit(size_txt, (si_x - size_txt.get_width() // 2, si_y + 28 - size_txt.get_height() // 2))

    tool_rects = []
    for i, tool in enumerate(TOOLS):
        x = start_x + i * (btn_w + 5)
        tool_rects.append((pygame.Rect(x, btn_y, btn_w, btn_h), tool))

    pal_rects = []
    for j, col in enumerate(PALETTE):
        cx = pal_x + j * (swatch + gap)
        pal_rects.append((pygame.Rect(cx, py, swatch, swatch), col))

    return tool_rects, pal_rects


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIN_W, WIN_H))
    pygame.display.set_caption("Paint — nerdparadise extended")
    clock = pygame.time.Clock()

    font = pygame.font.SysFont("Arial", 13)

    canvas = pygame.Surface((WIN_W, WIN_H - CANVAS_TOP))
    canvas.fill(WHITE)

    current_tool  = "brush"
    current_color = PALETTE[0]
    radius = 10

    drawing   = False
    start_pos = None
    last_pos  = None
    while True:
        pressed   = pygame.key.get_pressed()
        alt_held  = pressed[pygame.K_LALT]  or pressed[pygame.K_RALT]
        ctrl_held = pressed[pygame.K_LCTRL] or pressed[pygame.K_RCTRL]

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()

            if event.type == pygame.KEYDOWN:
                if (event.key == pygame.K_w and ctrl_held) or \
                   (event.key == pygame.K_F4 and alt_held) or \
                    event.key == pygame.K_ESCAPE:
                    pygame.quit(); sys.exit()

                if event.key == pygame.K_b: current_tool = "brush"
                if event.key == pygame.K_r: current_tool = "rect"
                if event.key == pygame.K_c: current_tool = "circle"
                if event.key == pygame.K_e: current_tool = "eraser"
                if event.key == pygame.K_DELETE:
                    canvas.fill(WHITE)

            if event.type == pygame.MOUSEWHEEL:
                radius = max(1, min(60, radius + event.y))

            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 4: radius = min(60, radius + 1)
                if event.button == 5: radius = max(1,  radius - 1)

                if event.button == 1:
                    mx, my = event.pos

                    if my < CANVAS_TOP:
                        drawing = False
                        start_pos = None
                        last_pos = None
                        tool_rects, pal_rects = draw_toolbar(
                            screen, font, current_tool, current_color, radius)
                        for rect, tool in tool_rects:
                            if rect.collidepoint(mx, my):
                                current_tool = tool
                        for rect, col in pal_rects:
                            if rect.collidepoint(mx, my):
                                current_color = col
                        continue

                    cy = my - CANVAS_TOP
                    drawing = True
                    start_pos = (mx, cy)
                    last_pos = (mx, cy)


            if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                if drawing and current_tool in ("rect", "circle") and start_pos:
                    mx, my = event.pos
                    cy = my - CANVAS_TOP
                    sx, sy = start_pos
                    if current_tool == "rect":
                        w, h = abs(mx - sx), abs(cy - sy)
                        if w > 2 and h > 2:
                            r = pygame.Rect(min(sx, mx), min(sy, cy), w, h)
                            pygame.draw.rect(canvas, current_color, r, 2)
                    elif current_tool == "circle":
                        rad = max(abs(mx - sx), abs(cy - sy)) // 2
                        if rad > 2:
                            cx2 = (sx + mx) // 2
                            cy2 = (sy + cy) // 2
                            pygame.draw.circle(canvas, current_color, (cx2, cy2), rad, 2)
                drawing = False
                start_pos = None
                last_pos = None

            if event.type == pygame.MOUSEMOTION:
                if drawing:
                    mx, my = event.pos
                    if my < CANVAS_TOP:
                        continue
                    cy = my - CANVAS_TOP

                    if current_tool in ("brush", "eraser"):
                        col = current_color if current_tool == "brush" else WHITE
                        if last_pos:
                            pygame.draw.line(canvas, col, last_pos, (mx, cy), radius * 2)
                            pygame.draw.circle(canvas, col, (mx, cy), radius)
                            pygame.draw.circle(canvas, col, last_pos, radius)
                        else:
                            pygame.draw.circle(canvas, col, (mx, cy), radius)
                        last_pos = (mx, cy)

        screen.fill(LIGHT_GRAY)
        screen.blit(canvas, (0, CANVAS_TOP))
        draw_toolbar(screen, font, current_tool, current_color, radius)

        mx, my = pygame.mouse.get_pos()
        if drawing and current_tool in ("rect", "circle") and start_pos:
            cy = my - CANVAS_TOP
            sx, sy = start_pos
            ex, ey = mx, cy
            if current_tool == "rect":
                w, h = abs(ex - sx), abs(ey - sy)
                if w > 0 and h > 0:
                    r = pygame.Rect(min(sx, ex), min(sy, ey) + CANVAS_TOP, w, h)
                    pygame.draw.rect(screen, current_color, r, 2)
            elif current_tool == "circle":
                rad = max(abs(ex - sx), abs(ey - sy)) // 2
                if rad > 0:
                    cx2 = (sx + ex) // 2
                    cy2 = (sy + ey) // 2 + CANVAS_TOP
                    pygame.draw.circle(screen, current_color, (cx2, cy2), rad, 2)

        if my >= CANVAS_TOP and current_tool in ("brush", "eraser"):
            col = DARK_GRAY if current_tool == "eraser" else current_color
            pygame.draw.circle(screen, col, (mx, my), radius, 1)

        pygame.display.flip()
        clock.tick(60)


if __name__ == "__main__":
    main()