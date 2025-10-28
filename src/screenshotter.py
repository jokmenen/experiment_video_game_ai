import ctypes
import logging
import time
from datetime import datetime
from pathlib import Path

import mss
import win32con
import win32gui
from PIL import ImageGrab
from PIL.Image import Image

from utils.logger import setup_logger

# --- WINDOWS DPI FIX ---
try:
    # SetProcessDpiAwareness(2) = PROCESS_PER_MONITOR_DPI_AWARE
    # This is the preferred method for Windows 8.1 and later
    ctypes.windll.shcore.SetProcessDpiAwareness(2)
except (AttributeError, OSError):
    try:
        # SetProcessDPIAware() is for Windows Vista and 7
        ctypes.windll.user32.SetProcessDPIAware()
    except (AttributeError, OSError):
        # Fallback if neither method works
        print("Warning: Could not set DPI awareness.")
# --- END OF DPI FIX ---

WINDOW_NAME = "Slay the Spire"
SCREENSHOT_FOLDER = Path("screenshots")
ACTIVE_CHECKING_INTERVAL_SECONDS = 0.1

log = setup_logger(
    level=logging.DEBUG,
    name="screenshotter",
    log_file="logs/screenshotter.log",
    console_output=True,
)


def setup_screenshot_folder():
    log.debug(f"Setting up screenshot folder at {SCREENSHOT_FOLDER}")
    SCREENSHOT_FOLDER.mkdir(parents=True, exist_ok=True)


def get_window_rect(window_hwnd):
    return win32gui.GetWindowRect(window_hwnd)


def get_window_rect_mss(window_hwnd):
    rect = win32gui.GetWindowRect(window_hwnd)
    return {
        "top": rect[1],
        "left": rect[0],
        "width": rect[2] - rect[0],
        "height": rect[3] - rect[1],
    }


def get_window(window_name: str):
    hwnd = win32gui.FindWindow(None, window_name)
    if hwnd:
        return hwnd
    else:
        raise Exception(f"Window '{window_name}' not found")


def is_window_active_and_foreground(hwnd):
    if not win32gui.IsWindowVisible(hwnd):
        return False

    # Check if minimized
    placement = win32gui.GetWindowPlacement(hwnd)
    if placement[1] == win32con.SW_SHOWMINIMIZED:
        return False

    # Check if foreground
    return win32gui.GetForegroundWindow() == hwnd


def setup():
    setup_screenshot_folder()


def main():
    log.info("Setting up screenshotter...")
    setup()

    log.info("Starting...")
    game_window = get_window(WINDOW_NAME)
    # log.info(f"Found window: {game_window.title}")
    bounds = get_window_rect(game_window)
    bounds_mss = get_window_rect_mss(game_window)
    log.debug(f"Window bounds: {bounds}")

    # Check if window is active
    log.info("Waiting for window to become active...")
    while not is_window_active_and_foreground(game_window):
        time.sleep(ACTIVE_CHECKING_INTERVAL_SECONDS)

    log.info("Window is active. making screenshot...")
    screenshot = ImageGrab.grab(bounds)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = SCREENSHOT_FOLDER / f"screenshot_{timestamp}.png"
    screenshot.save(filename)


if __name__ == "__main__":
    main()

"""
TODO:
- setup once, run screenshot func whenever called
- make it return PIL Image object
"""
