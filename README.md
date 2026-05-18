# 🎮 Tres en Raya — Minimax AI

Implementación del juego Tres en Raya  con interfaz visual en Pygame e inteligencia artificial usando el algoritmo **Minimax**. La IA es invencible: nunca pierde, en el peor caso empata.

---

## ¿Cómo funciona Minimax?

Minimax es un algoritmo de búsqueda adversarial usado en juegos de dos jugadores de suma cero:

- **X** es el jugador **maximizador** → busca `utility = +1` (ganar)
- **O** es el jugador **minimizador** → busca `utility = -1` (ganar)
- El algoritmo explora **todos los estados posibles** del juego y elige la jugada óptima
- La IA **nunca pierde** porque conoce el resultado de cada rama del árbol de juego

```
        Estado actual
           /    \
       X juega  X juega
        /           \
    O juega       O juega
    /    \         /    \
  ...   ...      ...   ...
  -1    +1        0    -1
        ↑
   X elige MAX → escoge esta rama
```

---

## Estructura del proyecto

```
tictactoe/
├── tictactoe.py      # Lógica del juego + interfaz Pygame
├── README.md         # Este archivo
├── .gitignore        # Archivos ignorados por Git
└── requirements.txt  # Dependencias
```

---

##  Métodos implementados

| Método | Descripción |
|---|---|
| `initial_state()` | Retorna el tablero 3×3 vacío |
| `player(board)` | Retorna qué jugador (X u O) debe mover |
| `actions(board)` | Retorna el conjunto de movimientos válidos `(i, j)` |
| `result(board, action)` | Retorna el nuevo tablero tras aplicar una acción |
| `winner(board)` | Retorna el ganador si existe, o `None` |
| `terminal(board)` | Retorna `True` si el juego terminó |
| `utility(board)` | Retorna `+1`, `-1` o `0` según el resultado |
| `minimax(board)` | Retorna la acción óptima para el jugador actual |


### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 3. Ejecutar el juego

```bash
python tictactoe.py
```

---

##  Cómo jugar

1. Al iniciar, elige tu ficha: **X** u **O**
2. Haz clic en una celda para colocar tu ficha
3. La IA responde automáticamente con Minimax
4. Haz clic en **↺ Nueva partida** para reiniciar y elegir de nuevo

---

##  Requisitos

- Python 3.8 o superior
- Pygame 2.x

---

## Licencia

MIT License — libre para usar, modificar y distribuir.
