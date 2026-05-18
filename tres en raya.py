"""
╔══════════════════════════════════════════════════════╗
║         TRES EN RAYA  —  con Minimax AI              ║
║  Métodos: Player, Actions, Result, Terminal, Utility ║
╚══════════════════════════════════════════════════════╝
Requisitos:  pip install pygame
Ejecutar:    python tres en raya.py
"""

import pygame
import sys
import math
import time


X = "X"
O = "O"
EMPTY = None


# ══════════════════════════════════════════════════════
#  LÓGICA DEL JUEGO (Minimax)
# ══════════════════════════════════════════════════════

def initial_state():
    """Retorna el estado inicial del tablero (3x3 vacío)."""
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Retorna qué jugador le toca mover (X u O).
    X siempre empieza primero.
    Se cuenta cuántas X y O hay; si hay igual cantidad, es turno de X.
    """
    x_count = sum(row.count(X) for row in board)
    o_count = sum(row.count(O) for row in board)
    return X if x_count == o_count else O


def actions(board):
    """
    Retorna el conjunto de acciones (i, j) disponibles en el tablero.
    Una acción es válida si la celda está vacía.
    """
    return {(i, j)
            for i in range(3)
            for j in range(3)
            if board[i][j] == EMPTY}


def result(board, action):
    """
    Retorna el nuevo tablero resultado de aplicar 'action' al 'board'.
    No modifica el tablero original (crea una copia).
    """
    i, j = action
    if board[i][j] != EMPTY:
        raise ValueError(f"Acción inválida: celda ({i},{j}) ya ocupada")

    # Copia profunda del tablero
    new_board = [row[:] for row in board]
    new_board[i][j] = player(board)
    return new_board


def winner(board):
    """
    Retorna el ganador (X u O) si hay uno, o None si no hay ganador aún.
    Revisa filas, columnas y diagonales.
    """
    # Filas
    for row in board:
        if row[0] == row[1] == row[2] and row[0] is not None:
            return row[0]

    # Columnas
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col] and board[0][col] is not None:
            return board[0][col]

    # Diagonal principal
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] is not None:
        return board[0][0]

    # Diagonal secundaria
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] is not None:
        return board[0][2]

    return None


def terminal(board):
    """
    Retorna True si el juego terminó (hay ganador o tablero lleno).
    Retorna False si el juego sigue.
    """
    if winner(board) is not None:
        return True
    return all(board[i][j] != EMPTY for i in range(3) for j in range(3))


def utility(board):
    """
    Retorna el valor del tablero terminal:
      +1  →  X ganó
      -1  →  O ganó
       0  →  empate
    Solo se llama cuando terminal(board) es True.
    """
    w = winner(board)
    if w == X:
        return 1
    elif w == O:
        return -1
    return 0


def minimax(board):
    """
    Retorna la acción óptima para el jugador actual usando Minimax.
    X es el jugador MAXIMIZADOR, O es el MINIMIZADOR.
    """
    if terminal(board):
        return None

    current = player(board)

    if current == X:
        # X quiere maximizar
        best_val = -math.inf
        best_action = None
        for action in actions(board):
            val = min_value(result(board, action))
            if val > best_val:
                best_val = val
                best_action = action
        return best_action
    else:
        # O quiere minimizar
        best_val = math.inf
        best_action = None
        for action in actions(board):
            val = max_value(result(board, action))
            if val < best_val:
                best_val = val
                best_action = action
        return best_action


def max_value(board):
    """Valor máximo alcanzable desde este estado (jugador X)."""
    if terminal(board):
        return utility(board)
    v = -math.inf
    for action in actions(board):
        v = max(v, min_value(result(board, action)))
    return v


def min_value(board):
    """Valor mínimo alcanzable desde este estado (jugador O)."""
    if terminal(board):
        return utility(board)
    v = math.inf
    for action in actions(board):
        v = min(v, max_value(result(board, action)))
    return v


#  INTERFAZ VISUAL  (Pygame)

# Dimensiones
WIDTH, HEIGHT = 540, 680
BOARD_TOP     = 140
CELL          = 160
GAP           = 8
BOARD_LEFT    = (WIDTH - (CELL * 3 + GAP * 2)) // 2

# Paleta de colores
BG         = (13, 13, 20)
PANEL_BG   = (22, 22, 35)
CELL_BG    = (30, 30, 48)
CELL_HOV   = (40, 40, 65)
ACCENT_X   = (80, 180, 255)    # azul para X
ACCENT_O   = (255, 100, 130)   # rosa para O
GOLD       = (255, 210, 60)
WHITE      = (230, 235, 255)
GRAY       = (100, 110, 140)
LINE_COL   = (50, 55, 80)
WIN_LINE   = (255, 210, 60)
BTN_BG     = (40, 40, 65)
BTN_HOV    = (60, 60, 95)
BTN_PRESS  = (80, 80, 120)


def draw_rounded_rect(surface, color, rect, radius=16, border=0, border_color=None):
    pygame.draw.rect(surface, color, rect, border_radius=radius)
    if border and border_color:
        pygame.draw.rect(surface, border_color, rect, border, border_radius=radius)


def get_winning_cells(board):
    """Retorna las celdas ganadoras para dibujar la línea."""
    lines = [
        [(0,0),(0,1),(0,2)], [(1,0),(1,1),(1,2)], [(2,0),(2,1),(2,2)],
        [(0,0),(1,0),(2,0)], [(0,1),(1,1),(2,1)], [(0,2),(1,2),(2,2)],
        [(0,0),(1,1),(2,2)], [(0,2),(1,1),(2,0)],
    ]
    for line in lines:
        vals = [board[r][c] for r, c in line]
        if vals[0] and vals[0] == vals[1] == vals[2]:
            return line
    return None


def cell_rect(row, col):
    x = BOARD_LEFT + col * (CELL + GAP)
    y = BOARD_TOP  + row * (CELL + GAP)
    return pygame.Rect(x, y, CELL, CELL)


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Tres en Raya  —  Minimax AI")
    clock = pygame.time.Clock()

    # Fuentes
    try:
        font_title  = pygame.font.SysFont("segoeuibold", 36, bold=True)
        font_sub    = pygame.font.SysFont("segoeui",     18)
        font_symbol = pygame.font.SysFont("segoeuibold", 88, bold=True)
        font_status = pygame.font.SysFont("segoeuibold", 22, bold=True)
        font_btn    = pygame.font.SysFont("segoeuibold", 20, bold=True)
        font_small  = pygame.font.SysFont("segoeui",     15)
    except Exception:
        font_title  = pygame.font.SysFont(None, 38, bold=True)
        font_sub    = pygame.font.SysFont(None, 20)
        font_symbol = pygame.font.SysFont(None, 90, bold=True)
        font_status = pygame.font.SysFont(None, 24, bold=True)
        font_btn    = pygame.font.SysFont(None, 22, bold=True)
        font_small  = pygame.font.SysFont(None, 16)

    # Estado
    board         = initial_state()
    human         = None        # X u O (elegido al inicio)
    ai_thinking   = False
    ai_timer      = 0
    game_over     = False
    anim_progress = {}          # (row,col) → 0..1 para animación
    hover_cell    = None

    # pantalla selección de jugador
    choosing = True

    def draw_choose():
        screen.fill(BG)
        # título
        t = font_title.render("TRES EN RAYA", True, WHITE)
        screen.blit(t, (WIDTH//2 - t.get_width()//2, 60))
        s = font_sub.render("Minimax AI  ·  ¿Con qué ficha juegas?", True, GRAY)
        screen.blit(s, (WIDTH//2 - s.get_width()//2, 108))

        # botones X y O
        bw, bh = 180, 180
        rx = WIDTH//2 - bw - 20
        ry = HEIGHT//2 - bh//2 - 20

        mx, my = pygame.mouse.get_pos()

        for symbol, bx, col in [(X, rx, ACCENT_X), (O, rx + bw + 40, ACCENT_O)]:
            r = pygame.Rect(bx, ry, bw, bh)
            hov = r.collidepoint(mx, my)
            draw_rounded_rect(screen, BTN_HOV if hov else BTN_BG, r, 24,
                              2, col)
            sym = font_symbol.render(symbol, True, col)
            screen.blit(sym, (bx + bw//2 - sym.get_width()//2,
                               ry + bh//2 - sym.get_height()//2))

        hint = font_small.render("La IA jugará con la otra ficha usando Minimax",
                                  True, GRAY)
        screen.blit(hint, (WIDTH//2 - hint.get_width()//2, ry + bh + 30))
        pygame.display.flip()

    while choosing:
        draw_choose()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = event.pos
                bw, bh = 180, 180
                rx = WIDTH//2 - bw - 20
                ry = HEIGHT//2 - bh//2 - 20
                if pygame.Rect(rx,          ry, bw, bh).collidepoint(mx, my):
                    human = X; choosing = False
                elif pygame.Rect(rx+bw+40, ry, bw, bh).collidepoint(mx, my):
                    human = O; choosing = False

    ai = O if human == X else X

    #  bucle principal 
    while True:
        dt = clock.tick(60)
        mx, my = pygame.mouse.get_pos()

        # detectar celda hover
        hover_cell = None
        if not game_over and player(board) == human:
            for row in range(3):
                for col in range(3):
                    if board[row][col] == EMPTY:
                        if cell_rect(row, col).collidepoint(mx, my):
                            hover_cell = (row, col)

        # animación de aparición
        for key in list(anim_progress.keys()):
            if anim_progress[key] < 1.0:
                anim_progress[key] = min(1.0, anim_progress[key] + dt / 150)

        # turno IA
        if not terminal(board) and player(board) == ai and not ai_thinking:
            ai_thinking = True
            ai_timer = pygame.time.get_ticks()

        if ai_thinking and pygame.time.get_ticks() - ai_timer > 400:
            action = minimax(board)
            if action:
                board = result(board, action)
                anim_progress[action] = 0.0
            ai_thinking = False
            if terminal(board):
                game_over = True

        #  DIBUJO 
        screen.fill(BG)

        # encabezado
        draw_rounded_rect(screen, PANEL_BG,
                          pygame.Rect(0, 0, WIDTH, 130), 0)
        title = font_title.render("TRES EN RAYA", True, WHITE)
        screen.blit(title, (WIDTH//2 - title.get_width()//2, 18))

        # estado del juego
        w = winner(board)
        if w:
            col = ACCENT_X if w == X else ACCENT_O
            msg = f"¡ {w}  GANA !"
        elif terminal(board):
            col = GOLD
            msg = "  EMPATE  "
        elif player(board) == human:
            col = ACCENT_X if human == X else ACCENT_O
            msg = f"Tu turno  ({human})"
        else:
            col = GRAY
            msg = f"IA pensando... ({ai})"

        status = font_status.render(msg, True, col)
        screen.blit(status, (WIDTH//2 - status.get_width()//2, 72))

        # indicadores de turno
        for sym, cx, c in [(X, 100, ACCENT_X), (O, WIDTH-100, ACCENT_O)]:
            active = (not terminal(board) and player(board) == sym) or \
                     (terminal(board) and w == sym)
            alpha_col = c if active else tuple(v//3 for v in c)
            lbl = font_sub.render(
                ("Tú" if sym == human else "IA"), True, alpha_col)
            sym_s = font_status.render(sym, True, alpha_col)
            screen.blit(sym_s, (cx - sym_s.get_width()//2, 45))
            screen.blit(lbl,   (cx - lbl.get_width()//2,   75))
            if active and not terminal(board):
                pygame.draw.circle(screen, c,
                                   (cx, 100), 4)

        # celdas del tablero
        win_cells = get_winning_cells(board) if terminal(board) else []

        for row in range(3):
            for col in range(3):
                r = cell_rect(row, col)
                is_win  = (row, col) in win_cells if win_cells else False
                is_hov  = hover_cell == (row, col)

                bg = (CELL_HOV if is_hov else
                      (35, 45, 35) if is_win else CELL_BG)
                draw_rounded_rect(screen, bg, r, 18,
                                  2 if is_win else 1,
                                  WIN_LINE if is_win else LINE_COL)

                val = board[row][col]
                if val:
                    prog = anim_progress.get((row, col), 1.0)
                    color = ACCENT_X if val == X else ACCENT_O
                    sym_surf = font_symbol.render(val, True, color)
                    # escalar con animación
                    scale = 0.4 + 0.6 * prog
                    sw = int(sym_surf.get_width()  * scale)
                    sh = int(sym_surf.get_height() * scale)
                    sym_scaled = pygame.transform.smoothscale(sym_surf, (sw, sh))
                    # opacidad
                    sym_scaled.set_alpha(int(255 * prog))
                    screen.blit(sym_scaled,
                                (r.centerx - sw//2, r.centery - sh//2))

        # línea ganadora
        if win_cells:
            r0 = cell_rect(*win_cells[0])
            r2 = cell_rect(*win_cells[2])
            pygame.draw.line(screen, WIN_LINE,
                             r0.center, r2.center, 6)

        # botón reiniciar
        btn = pygame.Rect(WIDTH//2 - 110, HEIGHT - 72, 220, 48)
        hov_btn = btn.collidepoint(mx, my)
        draw_rounded_rect(screen, BTN_HOV if hov_btn else BTN_BG,
                          btn, 14, 1, GRAY)
        btn_txt = font_btn.render("↺  Nueva partida", True, WHITE)
        screen.blit(btn_txt,
                    (btn.centerx - btn_txt.get_width()//2,
                     btn.centery - btn_txt.get_height()//2))

        # pie
        note = font_small.render(
            "IA usa algoritmo Minimax  ·  heurística: utility()", True,
            (60, 65, 90))
        screen.blit(note, (WIDTH//2 - note.get_width()//2, HEIGHT - 18))

        pygame.display.flip()

        # ── EVENTOS ──────────────────────────────────────────
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                # reiniciar
                if btn.collidepoint(event.pos):
                    board         = initial_state()
                    ai_thinking   = False
                    game_over     = False
                    anim_progress = {}
                    human         = None
                    choosing      = True
                    # volver a elegir
                    while choosing:
                        draw_choose()
                        for ev2 in pygame.event.get():
                            if ev2.type == pygame.QUIT:
                                pygame.quit(); sys.exit()
                            if ev2.type == pygame.MOUSEBUTTONDOWN:
                                mx2, my2 = ev2.pos
                                bw, bh = 180, 180
                                rx2 = WIDTH//2 - bw - 20
                                ry2 = HEIGHT//2 - bh//2 - 20
                                if pygame.Rect(rx2,       ry2, bw, bh).collidepoint(mx2, my2):
                                    human = X; choosing = False
                                elif pygame.Rect(rx2+bw+40, ry2, bw, bh).collidepoint(mx2, my2):
                                    human = O; choosing = False
                    ai = O if human == X else X

                # jugada humana
                elif not game_over and player(board) == human and not ai_thinking:
                    for row in range(3):
                        for col in range(3):
                            if (cell_rect(row, col).collidepoint(event.pos)
                                    and board[row][col] == EMPTY):
                                board = result(board, (row, col))
                                anim_progress[(row, col)] = 0.0
                                if terminal(board):
                                    game_over = True


if __name__ == "__main__":
    main()
