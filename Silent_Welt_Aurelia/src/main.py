import sys
import os
import json
import platform
import requests
import threading
from pathlib import Path
from PyQt6.QtWidgets import (QApplication, QLabel, QMenu, QDialog, QVBoxLayout, 
                            QHBoxLayout, QLineEdit, QPushButton, QFormLayout, 
                            QMessageBox, QComboBox, QFrame, QTextBrowser)
from PyQt6.QtCore import Qt, QPoint, QTimer, pyqtSignal, QThread
from PyQt6.QtGui import QPixmap, QAction

# 忽略 SSL 警告
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

print("[DEBUG] System Online. Loading modules...")

class ChatWorker(QThread):
    """后台线程：负责打电话给 AI"""
    response_ready = pyqtSignal(str)
    
    def __init__(self, message, settings, conversation_history=None):
        super().__init__()
        self.message = message
        self.settings = settings
        self.conversation_history = conversation_history or []
        
    def run(self):
        try:
            api_url = self.settings.get("api_url", "")
            api_key = self.settings.get("api_key", "")
            model = self.settings.get("model_name", "gpt-3.5-turbo")
            # 默认人设：强制不准有内心戏，强制简短
            default_prompt = "You are Fu Weijun. You are mute. You communicate in extremely short sentences or sign language descriptions (*actions*). DO NOT output internal thoughts in parentheses. Be cool and caring."
            system_prompt = self.settings.get("system_prompt", default_prompt)
            
            if not api_url or not api_key:
                self.response_ready.emit("请先在右键菜单-设置里配置 API Key 哦。")
                return

            headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {api_key}"
            }
            
            messages = []
            if system_prompt:
                messages.append({"role": "system", "content": system_prompt})
            
            for msg in self.conversation_history:
                messages.append({"role": "user", "content": msg}) 
            
            messages.append({"role": "user", "content": self.message})
            
            payload = {
                "model": model,
                "messages": messages,
                "stream": False
            }
            
            response = requests.post(api_url, json=payload, headers=headers, timeout=30, verify=False)
            
            if response.status_code == 200:
                data = response.json()
                if "choices" in data and len(data["choices"]) > 0:
                    reply = data["choices"][0]["message"]["content"]
                    self.response_ready.emit(reply)
                else:
                    self.response_ready.emit("老傅没听清 (API 格式错误)")
            else:
                self.response_ready.emit(f"连接断开了 (Error {response.status_code})")
                
        except Exception as e:
            self.response_ready.emit(f"发送失败: {str(e)}")

class SettingsDialog(QDialog):
    """设置窗口"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("设置")
        self.setFixedSize(400, 500)
        self.settings = self.load_settings()
        self.init_ui()
        
    def init_ui(self):
        layout = QVBoxLayout()
        form = QFormLayout()
        
        self.api_url = QLineEdit(self.settings.get("api_url", "https://api.openai.com/v1/chat/completions"))
        self.api_key = QLineEdit(self.settings.get("api_key", ""))
        self.api_key.setEchoMode(QLineEdit.EchoMode.Password)
        self.model = QLineEdit(self.settings.get("model_name", "gpt-3.5-turbo"))
        self.prompt = QLineEdit(self.settings.get("system_prompt", "You are Fu Weijun."))
        
        form.addRow("API URL:", self.api_url)
        form.addRow("API Key:", self.api_key)
        form.addRow("Model:", self.model)
        form.addRow("Persona:", self.prompt)
        
        layout.addLayout(form)
        
        save_btn = QPushButton("保存")
        save_btn.clicked.connect(self.save_settings)
        layout.addWidget(save_btn)
        
        self.setLayout(layout)
        
    def load_settings(self):
        if os.path.exists("config.json"):
            try:
                with open("config.json", "r") as f: return json.load(f)
            except: pass
        return {}
        
    def save_settings(self):
        settings = {
            "api_url": self.api_url.text().strip(),
            "api_key": self.api_key.text().strip(),
            "model_name": self.model.text().strip(),
            "system_prompt": self.prompt.text().strip()
        }
        with open("config.json", "w") as f: json.dump(settings, f)
        self.accept()

class DesktopPet(QLabel):
    def __init__(self):
        super().__init__()
        self.chat_input = None
        self.chat_history = None
        self.chat_worker = None
        self.conversation_history = []
        self.dragging = False
        self.drag_position = QPoint()
        
        self.init_ui()
        
    def init_ui(self):
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.Tool)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        
        screen = QApplication.primaryScreen().availableGeometry()
        w = int(screen.width() * 0.18)
        h = int(screen.height() * 0.33)
        w = max(w, 260)
        h = max(h, 350)
        self.setGeometry(screen.width() - w - 20, screen.height() - h - 20, w, h)
        
        self.load_pet_image("fu_half.png")
        self.create_chat_history()
        self.create_chat_input()
        self.show()
        
    def load_pet_image(self, path):
        if os.path.exists(path):
            pixmap = QPixmap(path)
            pixmap = pixmap.scaled(self.size(), Qt.AspectRatioMode.KeepAspectRatio, Qt.TransformationMode.SmoothTransformation)
            self.setPixmap(pixmap)
            self.setAlignment(Qt.AlignmentFlag.AlignBottom | Qt.AlignmentFlag.AlignHCenter)
        else:
            self.setText("图片丢失")

    def create_chat_history(self):
        self.chat_history = QTextBrowser(self)
        self.chat_history.setStyleSheet("background: transparent; border: none;")
        w = self.width() - 20
        h = int(self.height() * 0.8)
        self.chat_history.setGeometry(10, 10, w, h)
        self.chat_history.raise_()
        self.chat_history.show()

    def create_chat_input(self):
        self.chat_input = QLineEdit(self)
        self.chat_input.setPlaceholderText("傅卫军...")
        self.chat_input.setStyleSheet("""
            QLineEdit {
                background-color: rgba(0, 0, 0, 0.6);
                border: 1px solid #666;
                border-radius: 12px;
                padding: 5px 10px;
                color: white;
            }
            QLineEdit:focus {
                border: 1px solid #ff6b4a;
                background-color: rgba(0, 0, 0, 0.8);
            }
        """)
        self.chat_input.returnPressed.connect(self.send_message)
        w = self.width() - 20
        h = 35
        self.chat_input.setGeometry(10, self.height() - h - 10, w, h)
        self.chat_input.raise_()
        self.chat_input.show()

    def send_message(self):
        if not self.chat_input: return
        text = self.chat_input.text().strip()
        if not text: return
        
        self.chat_input.clear()
        self.add_bubble(text, is_me=True)
        
        settings = self.load_settings()
        self.chat_worker = ChatWorker(text, settings, self.conversation_history)
        self.chat_worker.response_ready.connect(self.on_ai_reply)
        self.chat_worker.start()

    def on_ai_reply(self, text):
        self.add_bubble(text, is_me=False)
        self.conversation_history.append(text)

    def add_bubble(self, text, is_me=True):
        if not self.chat_history: return
        
        # --- 最终修正：高对比度配色 ---
        if is_me:
            align = "right"
            bg = "rgba(0, 0, 0, 0.7)" 
            color = "#ff9e80" # 橙色字
            border = "1px solid #8a3324"
        else:
            align = "left"
            # 强制深色背景 + 纯白字 (防止看不清)
            bg = "rgba(20, 20, 20, 0.9)" 
            color = "#ffffff" # 纯白字
            border = "1px solid rgba(255,255,255,0.2)"
            
        html = f"""
        <div style="width: 100%; overflow: hidden; margin-bottom: 12px;">
            <div style="float: {align}; background-color: {bg}; color: {color}; 
                        padding: 10px 14px; 
                        border: {border};
                        border-radius: 10px; 
                        max-width: 75%; 
                        font-family: 'Segoe UI', sans-serif; 
                        font-size: 13px; 
                        line-height: 1.5;
                        box-shadow: 0 2px 5px rgba(0,0,0,0.3);">
                {text}
            </div>
        </div>
        """
        self.chat_history.append(html)
        self.chat_history.verticalScrollBar().setValue(self.chat_history.verticalScrollBar().maximum())

    def load_settings(self):
        if os.path.exists("config.json"):
            try:
                with open("config.json", "r") as f: return json.load(f)
            except: pass
        return {}

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.dragging = True
            self.drag_position = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
        elif event.button() == Qt.MouseButton.RightButton:
            self.show_menu(event.globalPosition().toPoint())
            
    def mouseMoveEvent(self, event):
        if self.dragging: self.move(event.globalPosition().toPoint() - self.drag_position)
            
    def mouseReleaseEvent(self, event):
        self.dragging = False
        
    def show_menu(self, pos):
        menu = QMenu(self)
        menu.addAction("⚙️ 设置").triggered.connect(lambda: SettingsDialog(self).exec())
        menu.addAction("❌ 退出").triggered.connect(QApplication.quit)
        menu.exec(pos)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    pet = DesktopPet()
    sys.exit(app.exec())
