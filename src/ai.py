import platform
import time
from datetime import datetime
from pathlib import Path

import mss
import pygetwindow as gw


def get_window_rect(window):
    """Get actual window rectangle accounting for DPI scaling."""
    if platform.system() == "Windows":
        try:
            import win32con
            import win32gui

            # Find the window handle
            hwnd = win32gui.FindWindow(None, window.title)
            if hwnd:
                # Get the actual window rectangle
                rect = win32gui.GetWindowRect(hwnd)
                return {
                    "top": rect[1],
                    "left": rect[0],
                    "width": rect[2] - rect[0],
                    "height": rect[3] - rect[1],
                }
        except ImportError:
            print("win32gui not available, using fallback method")

    # Fallback for other systems
    return {
        "top": window.top,
        "left": window.left,
        "width": window.width,
        "height": window.height,
    }


def capture_window_screenshots(
    window_title, interval_seconds=5, output_dir="screenshots"
):
    """
    Capture screenshots of a specific window at regular intervals.

    Args:
        window_title: Partial or full window title to match
        interval_seconds: Time between screenshots
        output_dir: Directory to save screenshots
    """
    Path(output_dir).mkdir(exist_ok=True)

    print(f"Looking for window containing: '{window_title}'")

    try:
        windows = gw.getWindowsWithTitle(window_title)
        if not windows:
            print(f"No window found with title containing '{window_title}'")
            print("\nAvailable windows:")
            for win in gw.getAllWindows():
                if win.title:
                    print(f"  - {win.title}")
            return

        target_window = windows[0]
        print(f"Found window: {target_window.title}")
        print(f"Capturing every {interval_seconds} seconds. Press Ctrl+C to stop.\n")

        with mss.mss() as sct:
            screenshot_count = 0

            while True:
                try:
                    # Refresh window info
                    target_window = gw.getWindowsWithTitle(window_title)[0]

                    if target_window.isMinimized:
                        print("Window minimized, waiting...")
                        time.sleep(interval_seconds)
                        continue

                    # Get window rect with proper handling
                    monitor = get_window_rect(target_window)

                    # Capture screenshot
                    screenshot = sct.grab(monitor)

                    # Save with timestamp
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    filename = f"{output_dir}/screenshot_{timestamp}.png"
                    mss.tools.to_png(screenshot.rgb, screenshot.size, output=filename)

                    screenshot_count += 1
                    print(f"Screenshot {screenshot_count} saved: {filename}")

                except IndexError:
                    print("Window closed or not found")
                    break

                time.sleep(interval_seconds)

    except KeyboardInterrupt:
        print(f"\nStopped. Total screenshots captured: {screenshot_count}")


if __name__ == "__main__":
    WINDOW_TITLE = "Slay the Spire"  # Change this
    INTERVAL = 5

    capture_window_screenshots(WINDOW_TITLE, INTERVAL)
