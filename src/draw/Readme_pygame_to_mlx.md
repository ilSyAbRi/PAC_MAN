# Pygame → MLX Table (`draw/windows.py`)

| Your Pygame function (`windows.py`) | MLX relative | Where to find it in `PAC_MAN/src/mlx_CLXV/` |
| :--- | :--- | :--- |
| `import pygame` | `from mlx import Mlx` (`m = Mlx()`) | `python/src/mlx/mlx.py` (lines 10–18) |
| `pygame.init()` | `m.mlx_init()` | `python/src/mlx/mlx.py` (lines 21–23), `src/mlx.h` (line 65), `src/mlx_init.c` |
| `pygame.display.set_mode((w, h))` + `pygame.display.set_caption(title)` | `m.mlx_new_window(mlx_ptr, w, h, title)` | `python/src/mlx/mlx.py` (lines 31–34), `src/mlx.h` (lines 72–73), `src/mlx_window.c` (lines 49–85) |
| `pygame.image.load("...png")` | `m.mlx_png_file_to_image(mlx_ptr, "...png")` | `python/src/mlx/mlx.py` (lines 198–206), `src/mlx.h` (lines 168–169), `src/mlx_png.c` |
| `pygame.font.Font(None, 24)` + `.render(txt, False, color)` + `blit` | `m.mlx_string_put(mlx_ptr, win_ptr, x, y, color, txt)` | `python/src/mlx/mlx.py` (lines 181–184), `src/mlx.h` (lines 161–163), `src/mlx_string_put.c` (lines 52–96) |
| `while self.running:` | `m.mlx_loop_hook(mlx_ptr, fn, param)` + `m.mlx_loop(mlx_ptr)` | `python/src/mlx/mlx.py` (lines 88–91, 140–152), `src/mlx_loop.c` (lines 8–47) |
| `pygame.event.get()` + `pygame.QUIT` (`self.running = False`) | `m.mlx_hook(win_ptr, 33, 0, fn, param)` + `m.mlx_loop_exit(mlx_ptr)` | `python/src/mlx/mlx.py` (lines 93–96, 154–177), `python/src/mlx/test/simple_test.py` (lines 13–27) |
| `pygame.KEYDOWN` + `pygame.K_*` | `m.mlx_hook(win_ptr, 2, 1, fn, param)` *(or `m.mlx_key_hook` for KeyRelease)* | `python/src/mlx/mlx.py` (lines 112–124, 154–177), `python/src/mlx/test/mlxtest.py` (lines 239–240) |
| `self.screen.fill((0, 0, 0))` | `m.mlx_clear_window(mlx_ptr, win_ptr)` | `python/src/mlx/mlx.py` (lines 36–39), `src/mlx.h` (line 74), `src/mlx_window.c` (lines 88–102) |
| `self.screen.blit(img, (x, y))` | `m.mlx_put_image_to_window(mlx_ptr, win_ptr, img, x, y)` | `python/src/mlx/mlx.py` (lines 73–76), `src/mlx.h` (lines 95–96), `src/mlx_image.c` |
| `pygame.display.flip()` | `m.mlx_do_sync(mlx_ptr)` *(auto-called in `mlx_loop`)* | `python/src/mlx/mlx.py` (lines 256–259), `src/mlx.h` (line 190), `src/mlx_loop.c` (line 18) |
| `pygame.quit()` | `m.mlx_destroy_image(mlx_ptr, img)` → `m.mlx_destroy_window(mlx_ptr, win_ptr)` → `m.mlx_release(mlx_ptr)` | `python/src/mlx/mlx.py` (lines 25–28, 46–49, 78–82), `python/src/mlx/test/mlxtest.py` (lines 260–273) |
