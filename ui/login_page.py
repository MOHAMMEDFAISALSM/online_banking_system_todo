from PyQt6.QtWidgets import (QWidget, QLabel, QLineEdit, QPushButton, 
                             QVBoxLayout, QHBoxLayout, QMessageBox, QFrame)
from PyQt6.QtCore import pyqtSignal, Qt
from core.auth_service import AuthService

class LoginPage(QWidget):
    loginSuccess = pyqtSignal(object)  # Emits user object

    def __init__(self):
        super().__init__()
        self.auth_service = AuthService()
        self.is_register_mode = False
        self.init_ui()

    def init_ui(self):
        self.setObjectName("LoginPage")
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Login box
        container = QFrame()
        container.setObjectName("Card")
        container.setFixedWidth(400)
        
        box_layout = QVBoxLayout(container)
        box_layout.setSpacing(15)
        box_layout.setContentsMargins(40, 40, 40, 40)

        # Title
        self.title_lbl = QLabel("ProBank Login")
        self.title_lbl.setObjectName("Heading")
        self.title_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        box_layout.addWidget(self.title_lbl)
        
        box_layout.addSpacing(10)

        # Inputs
        self.user_input = QLineEdit()
        self.user_input.setPlaceholderText("Username")
        box_layout.addWidget(self.user_input)

        self.pass_input = QLineEdit()
        self.pass_input.setPlaceholderText("Password")
        self.pass_input.setEchoMode(QLineEdit.EchoMode.Password)
        box_layout.addWidget(self.pass_input)

        # Buttons
        btn_layout = QVBoxLayout()
        
        self.action_btn = QPushButton("Login")
        self.action_btn.clicked.connect(self.handle_submit)
        btn_layout.addWidget(self.action_btn)

        self.switch_btn = QPushButton("Don't have an account? Register")
        self.switch_btn.setObjectName("SecondaryButton")
        self.switch_btn.setStyleSheet("border: none; color: #00E5FF; text-align: center;")
        self.switch_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.switch_btn.clicked.connect(self.toggle_mode)
        btn_layout.addWidget(self.switch_btn)
        
        box_layout.addLayout(btn_layout)

        layout.addWidget(container)
        self.setLayout(layout)

    def toggle_mode(self):
        self.is_register_mode = not self.is_register_mode
        if self.is_register_mode:
            self.title_lbl.setText("Create Account")
            self.action_btn.setText("Register")
            self.switch_btn.setText("Back to Login")
        else:
            self.title_lbl.setText("ProBank Login")
            self.action_btn.setText("Login")
            self.switch_btn.setText("Don't have an account? Register")

        self.user_input.clear()
        self.pass_input.clear()

    def handle_submit(self):
        username = self.user_input.text()
        password = self.pass_input.text()
        
        if not username or not password:
            QMessageBox.warning(self, "Error", "Please fill all fields")
            return

        if self.is_register_mode:
            self.handle_register(username, password)
        else:
            self.handle_login(username, password)

    def handle_login(self, username, password):
        user = self.auth_service.login(username, password)
        if user:
            self.loginSuccess.emit(user)
        else:
            QMessageBox.critical(self, "Login Failed", "Invalid username or password")

    def handle_register(self, username, password):
        success, msg = self.auth_service.register(username, password)
        if success:
            QMessageBox.information(self, "Success", f"{msg}\nPlease login now.")
            self.toggle_mode() # Switch back to login
        else:
            QMessageBox.warning(self, "Registration Failed", msg)
