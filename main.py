"""
main.py
Application Entry Point for Street View Feature Recognition Platform.
"""
import sys
import os
import ctypes
import traceback

from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import QFile, QTextStream

def exception_hook(exctype, value, tb):
    print(f"Exception: {value}")
    with open("crash.log", "w") as f:
        traceback.print_exception(exctype, value, tb, file=f)
    sys.exit(1)

sys.excepthook = exception_hook

from app.main_window import MainWindow

def main():
    # Set Windows AppUserModelID for proper taskbar icon handling
    try:
        myappid = 'com.zonalquasar.streetviewai.1.0'
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(myappid)
    except Exception:
        pass

    app = QApplication(sys.argv)
    
    # Load QSS
    qss_path = os.path.join(os.path.dirname(__file__), "app", "style.qss")
    if os.path.exists(qss_path):
        f = QFile(qss_path)
        if f.open(QFile.ReadOnly | QFile.Text):
            ts = QTextStream(f)
            app.setStyleSheet(ts.readAll())
    else:
        app.setStyle("Fusion")
    
    # Ensure checkpoints directory exists
    os.makedirs('checkpoints', exist_ok=True)
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
