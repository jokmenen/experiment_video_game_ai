import logging
import time
from pathlib import Path

# import mss
from PIL import ImageGrab
import win32con
import win32gui

from utils.logger import setup_logger

WINDOW_NAME = "Slay the Spire"
SCREENSHOT_FOLDER = Path("screenshots")

log = setup_logger(
    level=logging.DEBUG,
    name="screenshotter",
    log_file="logs/screenshotter.log",
    console_output=True,
)


def setup_screenshot_folder():
    log.debug(f"Setting up screenshot folder at {SCREENSHOT_FOLDER}")
    SCREENSHOT_FOLDER.mkdir(parents=True, exist_ok=True)


def get_window_bounds(window_hwnd):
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
    log.debug(f"Foreground window handle: {win32gui.GetForegroundWindow()}")
    log.debug(f"{win32gui.GetForegroundWindow() == hwnd}")
    return win32gui.GetForegroundWindow() == hwnd


def setup():
    setup_screenshot_folder()


def main():
    log.info("Setting up screenshotter...")
    setup()

    log.info("Starting...")
    game_window = get_window(WINDOW_NAME)
    # log.info(f"Found window: {game_window.title}")
    bounds = get_window_bounds(game_window)
    log.debug(f"Window bounds: {bounds}")

    # Check if window is active
    log.info("Waiting for window to become active...")
    while not is_window_active_and_foreground(game_window):
        time.sleep(1)

    log.info("Window is active. making screenshot...")
    with mss.mss() as sct:
        screenshot = sct.grab(bounds)
        output_file = SCREENSHOT_FOLDER / "screenshot.png"
        mss.tools.to_png(screenshot.rgb, screenshot.size, output=output_file)
        log.info(f"Screenshot saved to {output_file}")


if __name__ == "__main__":
    main()
