#!/usr/bin/env python3
"""
Project: Real Welt - Native Splash Screen Launcher
Creates a frameless, centered desktop window to display the HTML splash screen
without browser chrome for maximum immersion.
"""

import webview
import os
import sys
import subprocess
import threading
import time
from pathlib import Path


class Api:
    """API class to handle JavaScript calls from the HTML interface."""
    
    def __init__(self):
        self.script_dir = Path(__file__).parent.absolute()
    
    def launch_main(self):
        """Launch main.py and close the splash screen."""
        try:
            main_py_path = self.script_dir / "main.py"
            
            if not main_py_path.exists():
                print(f"❌ Error: main.py not found at {main_py_path}")
                return False
            
            print("🚀 Launching main.py...")
            
            # Launch main.py using subprocess.Popen for non-blocking execution
            # This allows the splash screen to close while main.py runs
            subprocess.Popen([
                sys.executable,  # Use the same Python interpreter
                str(main_py_path)
            ], cwd=str(self.script_dir))
            
            print("✓ main.py launched successfully")
            print("👋 Closing splash screen...")
            
            # Multiple approaches to ensure the application closes on macOS
            def close_application():
                time.sleep(0.3)  # Brief delay to ensure JavaScript callback completes
                print("🔚 Terminating splash screen application...")
                
                try:
                    # Method 1: Try to destroy all windows gracefully
                    for window in webview.windows:
                        try:
                            window.destroy()
                        except:
                            pass
                    
                    # Method 2: Try webview's terminate function if available
                    if hasattr(webview, 'terminate'):
                        webview.terminate()
                    
                except Exception as e:
                    print(f"⚠️  Graceful shutdown failed: {e}")
                
                # Method 3: Force exit as last resort (works reliably on all platforms)
                print("🔚 Force terminating application...")
                os._exit(0)
            
            # Start the close operation in a separate thread
            close_thread = threading.Thread(target=close_application, daemon=True)
            close_thread.start()
            
            return True
            
        except Exception as e:
            print(f"❌ Error launching main.py: {e}")
            return False


def get_html_path():
    """Get the absolute path to index.html in the same directory as this script."""
    script_dir = Path(__file__).parent.absolute()
    html_path = script_dir / "index.html"
    
    if not html_path.exists():
        print(f"Error: index.html not found at {html_path}")
        sys.exit(1)
    
    return html_path


def create_splash_window():
    """Create and configure the splash screen window."""
    html_path = get_html_path()
    
    # Convert to file:// URL for proper loading
    html_url = f"file:///{html_path.as_posix()}"
    
    # Create the API instance
    api = Api()
    
    # Create the webview window with splash screen configuration
    window = webview.create_window(
        title="PROJECT: REAL WELT",  # Title (won't be visible due to frameless)
        url=html_url,
        width=800,
        height=600,
        min_size=(600, 400),  # Minimum size to prevent too small windows
        resizable=False,      # Disable resizing for consistent splash look
        fullscreen=False,
        on_top=True,         # Keep splash on top initially
        shadow=True,         # Add subtle shadow for floating effect
        frameless=True,      # Remove window frame/borders
        easy_drag=True,      # Allow dragging by clicking anywhere on window
        transparent=True,    # Make window edges cleaner (OS dependent)
        js_api=api,          # Expose API to JavaScript
        x=None,              # Force OS to auto-center horizontally
        y=None,              # Force OS to auto-center vertically
    )
    
    return window


def on_window_loaded():
    """Callback function called when the window finishes loading."""
    print("✓ Virtual Human splash screen initialized successfully")
    print("✓ Window is now frameless, transparent, centered, and draggable")
    print("✓ JavaScript API connected - button is ready")
    print("✓ Click 'HOME / 回家' button to launch main application")


def main():
    """Main application entry point."""
    print("🚀 Launching PROJECT: REAL WELT Splash Screen...")
    print("📁 Loading index.html from current directory...")
    
    try:
        # Create the splash window
        window = create_splash_window()
        
        # Start the webview with debug mode disabled for production look
        webview.start(
            debug=False,           # Disable debug mode for clean experience
            http_server=False,     # Use file:// protocol instead of local server
            func=on_window_loaded, # Callback when window loads
        )
        
    except KeyboardInterrupt:
        print("\n👋 Splash screen closed by user")
    except Exception as e:
        print(f"❌ Error launching splash screen: {e}")
        sys.exit(1)
    finally:
        # Ensure clean exit
        print("🔚 Splash screen application terminated")
        sys.exit(0)


if __name__ == "__main__":
    main()