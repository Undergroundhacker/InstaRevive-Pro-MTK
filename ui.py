from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("InstaRevive Pro 🔥")
        self.setFixedSize(500, 600)
        self.setStyleSheet("""
            background: #0e0e0e;
            color: #00ff00;
            font-family: Segoe UI;
            font-size: 14px;
        """)

        layout = QVBoxLayout()

        title = QLabel("InstaRevive Pro – MTK Edition")
        title.setStyleSheet("font-size: 20px; color: #ff3333; font-weight: bold;")
        title.setAlignment(Qt.AlignCenter)

        self.log = QTextEdit()
        self.log.setStyleSheet("background: #111; color: #0f0; padding: 10px;")
        self.log.setReadOnly(True)

        def log(msg):
            self.log.append(f"⮞ {msg}")

        btn1 = QPushButton("🔧 Repair USB / SPD Port")
        btn1.clicked.connect(lambda: log("Repairing USB...") or self.run_cmd("python core/usb_repair.py"))

        btn2 = QPushButton("💣 Bypass All Locks")
        btn2.clicked.connect(lambda: log("Bypassing...") or self.run_cmd("python core/lock_bypass.py"))

        btn3 = QPushButton("👀 Read Pattern (SHA1)")
        btn3.clicked.connect(lambda: log("Reading pattern...") or self.run_cmd("python core/pattern_reader.py"))

        btn4 = QPushButton("🚫 Kill Installment Lock")
        btn4.clicked.connect(lambda: log("Killing installment...") or self.run_cmd("python core/installment_killer.py"))

        btn5 = QPushButton("⚡ FULL AUTO REVIVE (All-in-One)")
        btn5.setStyleSheet("background: #333; color: red; padding: 12px; font-weight: bold;")
        btn5.clicked.connect(self.full_auto)

        for btn in [btn1, btn2, btn3, btn4, btn5]:
            btn.setStyleSheet("padding: 10px; margin: 5px; background: #222; border: 1px solid #444;")

        layout.addWidget(title)
        layout.addWidget(btn1)
        layout.addWidget(btn2)
        layout.addWidget(btn3)
        layout.addWidget(btn4)
        layout.addWidget(btn5)
        layout.addWidget(QLabel("Logs:"))
        layout.addWidget(self.log)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

    def run_cmd(self, cmd):
        import subprocess
        try:
            output = subprocess.getoutput(cmd)
            self.log.append(f"<pre>{output}</pre>")
        except Exception as e:
            self.log.append(f"Error: {e}")

    def full_auto(self):
        self.log.append("<b>⚡ FULL AUTO REVIVE STARTED...</b>")
        cmds = [
            "python core/usb_repair.py",
            "python core/mtk_brom.py",
            "python core/lock_bypass.py",
            "python core/installment_killer.py",
            "adb reboot"
        ]
        for cmd in cmds:
            self.log.append(f"⮞ Running: {cmd}")
            self.run_cmd(cmd)
        self.log.append("<b>✅ Phone Revived! Rebooting...</b>")
