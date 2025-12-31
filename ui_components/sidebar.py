from PyQt6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel, QFrame, QButtonGroup
from PyQt6.QtCore import pyqtSignal, Qt

class Sidebar(QWidget):
    page_selected = pyqtSignal(int) # Emits index of page

    def __init__(self):
        super().__init__()
        self.setObjectName("Sidebar")
        self.setFixedWidth(250)
        self.btn_group = QButtonGroup(self) # Exclusive group
        self.btn_group.setExclusive(True)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # Header
        header = QFrame()
        header.setFixedHeight(80)
        header.setObjectName("SidebarHeader")
        header_layout = QVBoxLayout(header)
        title = QLabel("ProBank")
        title.setObjectName("Heading")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header_layout.addWidget(title)
        layout.addWidget(header)

        # Buttons
        self.add_nav_btn("Dashboard", 0, layout)
        self.add_nav_btn("Deposit", 1, layout)
        self.add_nav_btn("Withdraw", 2, layout)
        self.add_nav_btn("Transfer", 3, layout)
        
        # Default to Dashboard
        self.set_active_index(0)

        layout.addStretch()
        
        logout_btn = QPushButton("Logout")
        logout_btn.clicked.connect(lambda: self.page_selected.emit(-1)) # -1 for logout
        logout_container = QWidget()
        l_layout = QVBoxLayout(logout_container)
        l_layout.setContentsMargins(20, 20, 20, 20)
        l_layout.addWidget(logout_btn)
        layout.addWidget(logout_container)

        self.setLayout(layout)

    def add_nav_btn(self, text, index, parent_layout):
        btn = QPushButton(text)
        btn.setCheckable(True)
        # We don't need manual connection for UI state if we assume MainWindow handles it,
        # but for direct clicks we want to emit.
        btn.clicked.connect(lambda: self.page_selected.emit(index))
        
        self.btn_group.addButton(btn, index)
        
        wrapper = QWidget()
        w_layout = QVBoxLayout(wrapper)
        w_layout.setContentsMargins(10, 5, 10, 5)
        w_layout.addWidget(btn)
        parent_layout.addWidget(wrapper)

    def set_active_index(self, index):
        btn = self.btn_group.button(index)
        if btn:
            btn.setChecked(True)
