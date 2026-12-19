# Pygame → MiniLibX (MLX) Guide for `draw/windows.py`

This guide maps **every function, method, event, and variable** used in your `draw/windows.py` to its exact equivalent in **MiniLibX (`mlx_CLXV v2.2`)** located inside your `PAC_MAN/src/mlx_CLXV/` folder — plus an honest audit of what is **not** related to MLX, and a step-by-step guide on **how to search inside MLX yourself**.

---

## 1. Quick Summary Table (`draw/windows.py` → MLX)

Legend:
- **Direct match** — Exact 1-to-1 equivalent exists in MLX.
- **Different / Partial** — MLX can do the job, but works differently (read the details below!).
- **Pygame-only helper** — Not needed in MLX because MLX handles it automatically.

| Your Pygame code (`draw/windows.py`) | Line(s) | MLX Python equivalent (`m = Mlx()`) | Status | Where in `src/mlx_CLXV/` |
| :--- | :--- | :--- | :--- | :--- |
| `import pygame` | 1 | `from mlx import Mlx` + `m = Mlx()` | Direct match | `python/src/mlx/mlx.py:10` |
| `pygame.init()` | 5 | `mlx_ptr = m.mlx_init()` | Direct match | `python/src/mlx/mlx.py:21` / `src/mlx.h:65` |
| `pygame.display.set_mode((w, h))` | 6 | `win_ptr = m.mlx_new_window(mlx_ptr, w, h, title)` | Direct match | `python/src/mlx/mlx.py:31` / `src/mlx.h:72` |
| `pygame.display.set_caption(title)` | 8 | Passed as 4th argument `title` in `mlx_new_window(...)` | Different / Partial | `src/mlx_window.c:49` |
| `pygame.font.SysFont(name, size, bold)` | 9, 29 | **None** — MLX has only 1 built-in `10×20` bitmap font | Different / Partial | `src/mlx_string_put.c:52` / `src/mlx_font.c:8` |
| `font.render(text, True, (r, g, b))` | 65, 74–76, 83, 87 | `m.mlx_string_put(mlx_ptr, win_ptr, x, y, color_int, text)` | Different / Partial | `python/src/mlx/mlx.py:181` / `src/mlx_string_put.c:52` |
| `pygame.image.load("file.png")` | 22–28 | `img, w, h = m.mlx_png_file_to_image(mlx_ptr, "file.png")` | Direct match | `python/src/mlx/mlx.py:198` / `src/mlx.h:168` |
| `.convert()` / `.convert_alpha()` | 22–28 | **Not needed** (`mlx_png_file_to_image` already converts + keeps alpha) | Pygame-only helper | `src/mlx_png.c` / `man/man3/mlx_new_image.3:161` |
| `while self.running:` | 31 | `m.mlx_loop_hook(mlx_ptr, frame_fn, self)` + `m.mlx_loop(mlx_ptr)` | Different / Partial | `python/src/mlx/mlx.py:88, 140` / `src/mlx_loop.c:8` |
| `for event in pygame.event.get():` | 32 | Event hook callbacks (`mlx_hook`, `mlx_key_hook`, `mlx_mouse_hook`) | Different / Partial | `python/src/mlx/mlx.py:98–177` / `src/mlx.h:126–150` |
| `event.type == pygame.QUIT` | 33–34 | `m.mlx_hook(win_ptr, 33, 0, on_close, self)` → `m.mlx_loop_exit(mlx_ptr)` | Direct match | `python/src/mlx/mlx.py:93, 154` / `test/simple_test.py:27` |
| `event.type == pygame.KEYDOWN` | 35–55 | `m.mlx_hook(win_ptr, 2, 1, on_key_press, self)` *(or `mlx_key_hook` for KeyRelease)* | Direct match | `python/src/mlx/mlx.py:112, 154` / `test/mlxtest.py:240` |
| `event.key == pygame.K_*` | 35–55 | Compare `keycode` against X11 KeySym integers (`65307`, `32`, `49`, ...) | Direct match | `src/backend/mlx__xcb_event.c:17` |
| `self.screen.fill("Black")` | 58 | `m.mlx_clear_window(mlx_ptr, win_ptr)` | Different / Partial | `python/src/mlx/mlx.py:36` / `src/mlx_window.c:88` |
| `self.screen.blit(img, (x, y))` | 61, 63, 69, 70, 72, 82, 86 | `m.mlx_put_image_to_window(mlx_ptr, win_ptr, img, x, y)` | Direct match | `python/src/mlx/mlx.py:73` / `src/mlx.h:95` |
| `self.screen.blit(text_surf, (x, y))` | 66, 78–80, 84, 88 | Merged directly into `m.mlx_string_put(...)` | Different / Partial | `python/src/mlx/mlx.py:181` |
| `pygame.display.flip()` | 89 | `m.mlx_do_sync(mlx_ptr)` *(called automatically every iteration inside `mlx_loop`)* | Direct match | `python/src/mlx/mlx.py:256` / `src/mlx_loop.c:18` |
| `pygame.quit()` | 90 | `mlx_destroy_image` (all) → `mlx_destroy_window` → `mlx_release` | Direct match | `python/src/mlx/mlx.py:25, 46, 78` / `test/mlxtest.py:260–273` |

---

## 2. Detailed Explanation of Every Function You Use (and Its MLX Relative)

### 2.1 Importing & Initialization

- **Pygame (`windows.py` lines 1, 5):**
  ```python
  import pygame
  pygame.init()
  ```
  Loads Pygame and starts all its subsystems (video, fonts, events).

- **MLX equivalent (`src/mlx_CLXV/python/src/mlx/mlx.py` lines 10–23):**
  ```python
  from mlx import Mlx

  m = Mlx()
  mlx_ptr = m.mlx_init()
  ```
  - `Mlx()` loads the compiled C library `libmlx.so` using Python's `ctypes`.
  - `m.mlx_init()` opens the connection to the Linux graphical server (XCB + Vulkan) and returns an identifier pointer `mlx_ptr` (or `None` if it fails). You pass `mlx_ptr` into almost every other MLX call.

---

### 2.2 Creating the Window & Setting the Title

- **Pygame (`windows.py` lines 6, 8):**
  ```python
  self.screen = pygame.display.set_mode((width, height))
  pygame.display.set_caption(title)
  ```
  Creates an `800×800` window surface (`self.screen`), then sets its title bar to `"PAC_MAN"`.

- **MLX equivalent (`mlx.py` lines 31–34, `mlx.h` lines 72–73):**
  ```python
  win_ptr = m.mlx_new_window(mlx_ptr, width, height, title)
  ```
  - MLX combines **both** steps into one function: size + title at creation time.
  - Returns `win_ptr` (your window handle, or `None` if it fails).
  - **Difference:** MLX cannot change the window title after the window is created.

---

### 2.3 Loading Images + `.convert()` / `.convert_alpha()`

- **Pygame (`windows.py` lines 22–28):**
  ```python
  background_img = pygame.image.load("menu_celeste.png").convert()
  banner_img = pygame.image.load("btn_celeste.png").convert_alpha()
  ```
  - `pygame.image.load(...)` reads the PNG file from disk into a Pygame `Surface`.
  - `.convert()` converts a **solid** image (no transparency) to your display's native pixel format once so `blit()` is fast.
  - `.convert_alpha()` does the same while **keeping transparent pixels** (alpha channel) so rounded corners and hearts don't get black boxes.
  - *(Small note in your `windows.py` line 27: `hud_celeste1.png` is solid RGB, so `.convert()` is slightly cleaner than `.convert_alpha()`, though both work.)*

- **MLX equivalent (`mlx.py` lines 198–206, `mlx.h` lines 168–169):**
  ```python
  background_img, bg_w, bg_h = m.mlx_png_file_to_image(mlx_ptr, "menu_celeste.png")
  banner_img, btn_w, btn_h = m.mlx_png_file_to_image(mlx_ptr, "btn_celeste.png")
  ```
  - Returns a **3-tuple** `(img_ptr, width, height)` (in C, width & height are pointer output parameters; Python MLX converts them into a tuple).
  - **No `.convert()` or `.convert_alpha()` needed!** MLX loads the PNG straight into its native 32-bit `B8G8R8A8` GPU format with transparency support built in.
  - *(Note from `src/mlx_CLXV/src/mlx.h` line 33: MLX uses a minimal custom PNG loader, not `libpng`, so standard 8-bit RGB/RGBA PNGs — like all your `*_celeste*.png` files — are safest.)*
  - MLX also supports `.xpm` files via `m.mlx_xpm_file_to_image(mlx_ptr, "file.xpm")`.

---

### 2.4 Fonts & Drawing Text *(Biggest Difference Between Pygame and MLX!)*

- **Pygame (`windows.py` lines 9, 29, 65–66, 74–80, 83–88):**
  ```python
  self.front = pygame.font.SysFont("nanumsquareround", 20, bold=True)
  text_menu = self.front.render(item, True, (246, 238, 220))
  self.screen.blit(text_menu, (287, 211))
  ```
  Pygame does text in **3 steps**:
  1. Load any system TrueType font at any size & boldness (`SysFont`).
  2. Render text into a temporary image (`render(text, antialias=True, (R, G, B))`).
  3. Stamp that image onto the screen (`blit`).

- **MLX equivalent (`mlx.py` lines 181–184, `src/mlx_string_put.c` lines 52–96):**
  ```python
  # Color is a single hex integer 0xRRGGBB (or 0xAARRGGBB):
  # (246, 238, 220) -> (246 << 16) | (238 << 8) | 220 -> 0xF6EEDC
  color = 0xF6EEDC
  m.mlx_string_put(mlx_ptr, win_ptr, 287, 211, color, item)
  ```
  - MLX does text in **1 step**: draws the string straight to `(x, y)` on `win_ptr`.
  - **What is NOT in MLX:**
    1. **No custom fonts, no font sizes, no bold, no anti-aliasing (`True`):** MLX has **one single hard-coded bitmap font** (`src/mlx_CLXV/src/mlx_font.c`: `1140×20` atlas of 95 ASCII characters, each character fixed at **`10px` wide × `20px` tall**).
    2. **Color format is an integer, not an `(R, G, B)` tuple:**
       ```python
       def rgb_to_mlx(r, g, b):
           return (0xFF << 24) | (r << 16) | (g << 8) | b
       ```
       *(In `src/mlx_string_put.c` line 76, `mlx_string_put` automatically sets the alpha byte to `0xFF`, so `0xF6EEDC` and `0xFFF6EEDC` both work!)*
    3. **How to get custom fonts in MLX if you ever need them:** Either use `mlx_string_put`'s built-in font for dynamic numbers (Score/Time/Level), OR save styled titles/buttons as PNG images and draw them with `mlx_put_image_to_window`.

---

### 2.5 The Main Game Loop (`while self.running:` vs `mlx_loop`)

- **Pygame (`windows.py` lines 31–89):**
  ```python
  while self.running:
      # 1. Check events
      # 2. Draw frame
      # 3. Flip screen
  ```
  **You** own the `while` loop and ask Pygame for events each iteration (**polling**).

- **MLX equivalent (`mlx.py` lines 88–96 & 140–152, `src/mlx_loop.c` lines 8–54):**
  ```python
  m.mlx_loop_hook(mlx_ptr, render_frame, self)  # MLX calls render_frame(self) continuously
  m.mlx_loop(mlx_ptr)                           # Starts MLX's own infinite while loop!
  ```
  - **MLX owns the infinite loop** (`while (mlx->loop_ever > 0)` in `src/mlx_loop.c` line 16).
  - `mlx_loop(mlx_ptr)` **blocks** and never returns until one of your callbacks calls **`m.mlx_loop_exit(mlx_ptr)`**.
  - `mlx_loop_hook(mlx_ptr, render_frame, self)` registers the function MLX calls repeatedly whenever no event is waiting — this replaces the drawing body inside your `while self.running:`.
  - *(Note from `mlx.py` line 85: during `mlx_loop()`, `Ctrl+C` in the terminal won't stop Python; use `ESC`, `[X]`, or `Ctrl+\`.)*

---

### 2.6 Handling Events (Quit `[X]` & Keyboard Keys)

- **Pygame (`windows.py` lines 32–55):**
  ```python
  for event in pygame.event.get():
      if event.type == pygame.QUIT:
          self.running = False
      elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
          self.running = False
      ...
  ```

- **MLX equivalent (`mlx.py` lines 112–177, `test/mlxtest.py` lines 239–245):**
  In MLX, you register **callback functions** (hooks) on your window **before** calling `m.mlx_loop(mlx_ptr)`:

  1. **Closing the window via `[X]` button (`pygame.QUIT`):**
     ```python
     def on_close(self):
         m.mlx_loop_exit(self.mlx_ptr)

     # Event 33 = X11 ClientMessage (WM_DELETE_WINDOW), mask = 0
     m.mlx_hook(win_ptr, 33, 0, on_close, self)
     ```
     Calling `m.mlx_loop_exit(mlx_ptr)` sets `loop_ever = 0` so `mlx_loop()` exits cleanly — exact equivalent of `self.running = False`.

  2. **Pressing a key (`pygame.KEYDOWN`):**
     ```python
     def on_key_press(keycode, self):
         if keycode == 65307:        # ESC
             m.mlx_loop_exit(self.mlx_ptr)
         elif keycode == 32:         # SPACE
             self.state = "game"
         elif keycode == 109:        # m
             self.state = "menu"

     # Event 2 = X11 KeyPress, mask 1 = KeyPressMask (exact match for pygame.KEYDOWN!)
     m.mlx_hook(win_ptr, 2, 1, on_key_press, self)
     ```
     > **Gotcha (`mlx.h` line 132):** The shortcut `m.mlx_key_hook(win_ptr, fn, self)` fires on **KeyRelease** (when you *let go* of the key), NOT KeyPress! To match `pygame.KEYDOWN` (fires immediately when pressed), use **`m.mlx_hook(win_ptr, 2, 1, fn, self)`** (just like `test/mlxtest.py` line 240).

  3. **Keycode translation table (Pygame constants → MLX X11 KeySyms on Linux):**
     In `src/backend/mlx__xcb_event.c` line 17, MLX calls `xcb_key_press_lookup_keysym()`, so `keycode` is the **X11 KeySym** (for normal letters/digits, that's just Python's `ord('m')`!):

     | Key | Your Pygame code | MLX `keycode` (Linux X11) | Easy Python way |
     | :--- | :--- | :--- | :--- |
     | Escape | `pygame.K_ESCAPE` | `65307` (`0xFF1B`) | `65307` |
     | Space | `pygame.K_SPACE` | `32` | `ord(' ')` |
     | `m` | `pygame.K_m` | `109` | `ord('m')` |
     | `1` | `pygame.K_1` | `49` | `ord('1')` |
     | `2` | `pygame.K_2` | `50` | `ord('2')` |
     | `3` | `pygame.K_3` | `51` | `ord('3')` |
     | `4` | `pygame.K_4` | `52` | `ord('4')` |
     | `p` | `pygame.K_p` | `112` | `ord('p')` |
     | `n` | `pygame.K_n` | `110` | `ord('n')` |
     | *(Future)* `w / a / s / d` | `K_w / K_a / K_s / K_d` | `119 / 97 / 115 / 100` | `ord('w')`, etc. |
     | *(Future)* Arrows `← ↑ → ↓` | `K_LEFT / K_UP / K_RIGHT / K_DOWN` | `65361 / 65362 / 65363 / 65364` | `0xFF51` – `0xFF54` |

---

### 2.7 Clearing, Drawing Images, & Flipping the Screen

- **`self.screen.fill("Black")` (`windows.py` line 58):**
  - **MLX equivalent:** `m.mlx_clear_window(mlx_ptr, win_ptr)` (`mlx.py` lines 36–39).
  - **Difference:** `mlx_clear_window` **only** clears to **black**! It cannot take `"Purple"` or an RGB tuple. Because your code uses `"Black"`, it matches `mlx_clear_window` directly. (If you ever needed a colored background without a PNG in MLX, you'd create an image with `mlx_new_image` and fill its pixel buffer via `mlx_get_data_addr`.)

- **`self.screen.blit(img, (x, y))` (`windows.py` lines 61–88):**
  - **MLX equivalent:** `m.mlx_put_image_to_window(mlx_ptr, win_ptr, img_ptr, x, y)` (`mlx.py` lines 73–76).
  - Same coordinate system: `(0, 0)` is top-left, `x` increases right, `y` increases down.

- **`pygame.display.flip()` (`windows.py` line 89):**
  - **MLX equivalent:** `m.mlx_do_sync(mlx_ptr)` (`mlx.py` lines 256–259), or `m.mlx_sync(mlx_ptr, Mlx.SYNC_WIN_FLUSH, win_ptr)`.
  - Even simpler: `mlx_loop()` already calls `mlx_do_sync(mlx)` automatically on every loop cycle (`src/mlx_loop.c` line 18)!

---

### 2.8 Closing & Freeing Resources

- **Pygame (`windows.py` line 90):**
  ```python
  pygame.quit()
  ```
  Automatically destroys all windows, images, and fonts in one call.

- **MLX equivalent (`mlx.py` lines 25–28, 46–49, 78–82; `test/mlxtest.py` lines 260–273):**
  After `m.mlx_loop(mlx_ptr)` finishes, you clean up manually in reverse order:
  ```python
  # 1. Destroy every loaded/created image
  m.mlx_destroy_image(mlx_ptr, background_img)
  m.mlx_destroy_image(mlx_ptr, game_img)
  m.mlx_destroy_image(mlx_ptr, banner_img)
  m.mlx_destroy_image(mlx_ptr, highscores_img)
  m.mlx_destroy_image(mlx_ptr, instructions_img)
  m.mlx_destroy_image(mlx_ptr, hud_img)
  m.mlx_destroy_image(mlx_ptr, heart_img)

  # 2. Destroy the window
  m.mlx_destroy_window(mlx_ptr, win_ptr)

  # 3. Release MLX display connection
  m.mlx_release(mlx_ptr)
  ```

---

## 3. Audit: What in `draw/windows.py` Is NOT Related to MLX?

### A. Pure Python (Not MLX, Not Pygame — 100% Portable!)
Everything below is standard Python and stays **exact same** whether you use Pygame or MLX:
- `class pygamewindows:` and `def __init__(self, width, height, title):` (lines 3–4)
- `if __name__ == "__main__":` (lines 92–93)
- State & game variables: `self.running`, `self.state`, `self.stopped`, `self.lives`, `self.score`, `self.level`, `self.time_left`, `self.menu_items`, `pos_ofbox`, `text_menucolor`, `text_menupos` (lines 7, 10–21)
- Loops, math, and strings: `for item in self.menu_items:`, `y = y + 70`, `for i in range(self.lives):`, `136 + i * 24`, f-strings like `f"Score: {self.score}     Lvl: {self.level}"` (lines 60–76)

### B. Unused Leftover Variables in `draw/windows.py`
- Line 17: `size_ofbox = (270, 45)` — **unused** (left over from before `btn_celeste.png`).
- Line 18: `color_ofbox = (38, 36, 66)` — **unused** (left over from before `btn_celeste.png`).

*(You can safely delete lines 17–18 anytime!)*

### C. Pygame-Specific Items in Your Current Code With No Direct MLX Function
1. **`pygame.font.SysFont("nanumsquareround", 20, bold=True)` & `.render(..., True, ...)`** — MLX has no custom font family, bold, size, or anti-aliasing; only `mlx_string_put`'s single `10×20` bitmap font.
2. **`.convert()` and `.convert_alpha()`** — Pygame-only speed optimization; unnecessary in MLX because `mlx_png_file_to_image()` loads straight into GPU format with alpha.
3. **`pygame.display.set_caption(title)`** — Not a separate function in MLX; title is set inside `mlx_new_window()`.
4. **`self.screen.fill("Black")`** — MLX's `mlx_clear_window()` only clears to black and takes no color argument.

### D. Pygame Features You MUST Avoid in Future Steps (Strictly NOT in MLX!)
Per the 42 Pac-Man subject (Chapter IV — MLX equivalence rule), **never** use these Pygame modules because MLX has no equivalent:
- `pygame.draw.*` (`draw.rect`, `draw.circle`, `draw.line`) → Instead, draw pixels into an image buffer (`Surface.set_at` / MLX `mlx_new_image` + `mlx_get_data_addr`) or load `.png` sprites!
- `pygame.transform.*` (`scale`, `rotate`, `flip`) → Pre-make your `.png` sprites at the exact pixel sizes you need!
- `pygame.sprite.*` → Manage Pac-Man, ghosts, and pacgums with your own simple Python classes/lists.
- `pygame.mixer.*` → MLX has zero audio support.
- `pygame.time.Clock` → Use standard Python `time.monotonic()` instead.

---

## 4. How Your Window Pattern Looks in Real MLX (Mini Skeleton)

Seeing the whole lifecycle side-by-side makes the difference between Pygame's `while` loop and MLX's hooks crystal clear:

```python
from mlx import Mlx

class MlxWindow:
    def __init__(self, width, height, title):
        self.m = Mlx()
        self.mlx_ptr = self.m.mlx_init()
        self.win_ptr = self.m.mlx_new_window(self.mlx_ptr, width, height, title)
        self.state = "menu"

        # Load PNGs (no .convert() / .convert_alpha() needed!)
        self.bg_img, _, _ = self.m.mlx_png_file_to_image(self.mlx_ptr, "menu_celeste.png")
        self.btn_img, _, _ = self.m.mlx_png_file_to_image(self.mlx_ptr, "btn_celeste.png")

        # Register hooks BEFORE mlx_loop()
        self.m.mlx_hook(self.win_ptr, 2, 1, self.on_key_press, None)   # pygame.KEYDOWN
        self.m.mlx_hook(self.win_ptr, 33, 0, self.on_close, None)      # pygame.QUIT ([X])
        self.m.mlx_loop_hook(self.mlx_ptr, self.render, None)          # body of while self.running

        # Start MLX infinite loop
        self.m.mlx_loop(self.mlx_ptr)

        # Manual cleanup after mlx_loop_exit()
        self.m.mlx_destroy_image(self.mlx_ptr, self.bg_img)
        self.m.mlx_destroy_image(self.mlx_ptr, self.btn_img)
        self.m.mlx_destroy_window(self.mlx_ptr, self.win_ptr)
        self.m.mlx_release(self.mlx_ptr)

    def on_close(self, _param):
        self.m.mlx_loop_exit(self.mlx_ptr)

    def on_key_press(self, keycode, _param):
        if keycode == 65307:          # ESC
            self.m.mlx_loop_exit(self.mlx_ptr)
        elif keycode == ord("1") and self.state == "menu":
            self.state = "game"
        elif keycode == ord("m"):
            self.state = "menu"

    def render(self, _param):
        self.m.mlx_clear_window(self.mlx_ptr, self.win_ptr)
        self.m.mlx_put_image_to_window(self.mlx_ptr, self.win_ptr, self.bg_img, 0, 0)
        self.m.mlx_put_image_to_window(self.mlx_ptr, self.win_ptr, self.btn_img, 265, 200)
        self.m.mlx_string_put(self.mlx_ptr, self.win_ptr, 287, 211, 0xF6EEDC, "1 - Start Game")
```

---

## 5. How to Search Inside MLX Yourself (Paths, Files & Commands)

Everything you need is already inside your `PAC_MAN/` repo. Here is the exact map of where to look:

### 5.1 Important Paths in `PAC_MAN/`

| What you want to check | Exact path inside `PAC_MAN/` | Why open this file? |
| :--- | :--- | :--- |
| **All Python MLX methods & return tuples** | `src/mlx_CLXV/python/src/mlx/mlx.py` | **Start here!** All 29 Python methods in one 268-line file, showing exact arguments and tuple return values. |
| **All C prototypes & official notes** | `src/mlx_CLXV/src/mlx.h` | Best quick reference for rules, return values, pixel formats (`B8G8R8A8`), and hook behavior. |
| **Short Python example** | `src/mlx_CLXV/python/src/mlx/test/simple_test.py` | 29-line working example: window, text, mouse, keyboard, `[X]` close (`33`), and `mlx_loop`. |
| **Full Python example** | `src/mlx_CLXV/python/src/mlx/test/mlxtest.py` | Shows PNG/XPM loading, pixel buffer drawing (`mlx_get_data_addr`), `mlx_sync`, KeyPress (`2`), `[X]` (`33`), and full cleanup. |
| **Official man pages** | `src/mlx_CLXV/man/man3/` | 6 manuals: `mlx.3`, `mlx_new_window.3`, `mlx_new_image.3`, `mlx_pixel_put.3`, `mlx_loop.3`, `mlx_extra.3`. |
| **C source implementation** | `src/mlx_CLXV/src/` | Open a `.c` file when you want to see how MLX actually works (e.g., `mlx_string_put.c`, `mlx_png.c`, `mlx_loop.c`, `mlx_window.c`, `backend/mlx__xcb_event.c`). |
| **Installable Python `.whl`** | `ubuntu/mlx-2.2-py3-none-any.whl` *(or `fedora/`)* | Install in a venv with `pip install ubuntu/mlx-2.2-py3-none-any.whl`. |

### 5.2 Fast Terminal Commands to Search MLX (run from `~/git_hub/PAC_MAN`)

1. **List EVERY Python MLX method and its line number:**
   ```bash
   grep -n "def mlx_" src/mlx_CLXV/python/src/mlx/mlx.py
   ```

2. **Search for any keyword** (replace `png` with `hook`, `window`, `string`, `clear`, `sync`, `mouse`, etc.):
   ```bash
   grep -rn "png" src/mlx_CLXV/src/mlx.h src/mlx_CLXV/python/src/mlx/
   ```

3. **Search how a function is used in real examples:**
   ```bash
   grep -rn "mlx_hook" src/mlx_CLXV/python/src/mlx/test/
   ```

4. **Read any MLX manual page directly in the terminal:**
   ```bash
   man src/mlx_CLXV/man/man3/mlx.3
   man src/mlx_CLXV/man/man3/mlx_new_window.3
   man src/mlx_CLXV/man/man3/mlx_new_image.3
   man src/mlx_CLXV/man/man3/mlx_pixel_put.3
   man src/mlx_CLXV/man/man3/mlx_loop.3
   man src/mlx_CLXV/man/man3/mlx_extra.3
   ```

5. **Inspect the Python `Mlx` class directly (once installed in your venv):**
   ```bash
   python3 -c "from mlx import Mlx; help(Mlx)"
   ```

---

## 6. Complete Index of All 29 Python MLX Methods (`mlx.py`)

So you never have to guess if a function exists in MLX, here is **every single method** in `src/mlx_CLXV/python/src/mlx/mlx.py`:

### Initialization & Cleanup
| Method | `mlx.py` line | What it does |
| :--- | :--- | :--- |
| `mlx_init()` | 21 | Initializes MLX and returns `mlx_ptr`. |
| `mlx_release(mlx_ptr)` | 25 | Disconnects from display and frees MLX resources. |

### Windows & Direct Drawing
| Method | `mlx.py` line | What it does |
| :--- | :--- | :--- |
| `mlx_new_window(mlx_ptr, width, height, title)` | 31 | Opens a new window with given size and title; returns `win_ptr`. |
| `mlx_clear_window(mlx_ptr, win_ptr)` | 36 | Clears the entire window to black. |
| `mlx_pixel_put(mlx_ptr, win_ptr, x, y, color)` | 41 | Draws 1 pixel directly to the window (slow for big areas; use images instead). |
| `mlx_destroy_window(mlx_ptr, win_ptr)` | 46 | Closes and destroys a window. |
| `mlx_string_put(mlx_ptr, win_ptr, x, y, color, string)` | 181 | Draws text at `(x, y)` using MLX's built-in `10×20` bitmap font. |

### Images (Fast Rendering & Sprites)
| Method | `mlx.py` line | What it does |
| :--- | :--- | :--- |
| `mlx_new_image(mlx_ptr, width, height)` | 52 | Creates a blank image buffer in memory; returns `img_ptr`. *(Great for drawing the maze walls!)* |
| `mlx_get_data_addr(img_ptr)` | 61 | Returns `(memoryview_bytes, bits_per_pixel, size_line, format)` so you can paint raw pixels fast. |
| `mlx_put_image_to_window(mlx_ptr, win_ptr, img_ptr, x, y)` | 73 | Draws an image onto the window at `(x, y)` (MLX's `blit`). |
| `mlx_destroy_image(mlx_ptr, img_ptr)` | 78 | Frees an image from memory. |
| `mlx_xpm_file_to_image(mlx_ptr, filename)` | 187 | Loads a `.xpm` file; returns `(img_ptr, width, height)`. |
| `mlx_png_file_to_image(mlx_ptr, filename)` | 198 | Loads a `.png` file (with alpha); returns `(img_ptr, width, height)`. |

### Main Loop & Events (Hooks)
| Method | `mlx.py` line | What it does |
| :--- | :--- | :--- |
| `mlx_loop(mlx_ptr)` | 88 | Starts the infinite event/render loop until `mlx_loop_exit()` is called. |
| `mlx_loop_exit(mlx_ptr)` | 93 | Stops `mlx_loop()` cleanly. |
| `mlx_loop_hook(mlx_ptr, callback, param)` | 140 | Calls `callback(param)` repeatedly when idle (your per-frame update/draw function). |
| `mlx_key_hook(win_ptr, callback, param)` | 112 | Calls `callback(keycode, param)` on **KeyRelease**. |
| `mlx_mouse_hook(win_ptr, callback, param)` | 98 | Calls `callback(button, x, y, param)` on mouse click. |
| `mlx_expose_hook(win_ptr, callback, param)` | 126 | Calls `callback(param)` when the window needs redrawing (X11). |
| `mlx_hook(win_ptr, x_event, x_mask, callback, param)` | 154 | Generic X11 event hook: use `x_event=2, x_mask=1` for **KeyPress** and `x_event=33, x_mask=0` for **`[X]` close**. |

### Extra Utilities (Mouse, Keyboard, Screen, Sync)
| Method | `mlx.py` line | What it does |
| :--- | :--- | :--- |
| `mlx_mouse_hide(mlx_ptr)` | 212 | Hides the mouse cursor. |
| `mlx_mouse_show(mlx_ptr)` | 217 | Shows the mouse cursor again. |
| `mlx_mouse_move(win_ptr, x, y)` | 222 | Moves the mouse cursor to `(x, y)`. |
| `mlx_mouse_get_pos(win_ptr)` | 228 | Returns `(ret, x, y)` of the current mouse position. |
| `mlx_do_key_autorepeatoff(mlx_ptr)` | 236 | Disables repeated key events while holding a key down. |
| `mlx_do_key_autorepeaton(mlx_ptr)` | 241 | Re-enables key auto-repeat. |
| `mlx_get_screen_size(mlx_ptr)` | 247 | Returns `(ret, screen_w, screen_h)` of the monitor. |
| `mlx_do_sync(mlx_ptr)` | 256 | Flushes all pending draw commands to the display (like `display.flip()`). |
| `mlx_sync(mlx_ptr, cmd, img_or_win_ptr)` | 261 | Fine-grained GPU sync (`Mlx.SYNC_IMAGE_WRITABLE=1`, `SYNC_WIN_FLUSH=2`, `SYNC_WIN_COMPLETED=3`). |
