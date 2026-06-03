import carla
import time
import random

# c = carla.Client("127.0.0.1", 2000)
# c.set_timeout(5.0)
# world = c.load_world("Town05")
# world_map = world.get_map()
import ctypes
import ctypes.wintypes
def cb(hwnd, _):
    if ctypes.windll.user32.IsWindowVisible(hwnd):
        b = ctypes.create_unicode_buffer(256)
        ctypes.windll.user32.GetWindowTextW(hwnd, b, 256)
        if b.value: print(b.value)
    return True
ctypes.windll.user32.EnumWindows(ctypes.WINFUNCTYPE(ctypes.c_bool,ctypes.c_int,ctypes.c_int)(cb), 0)