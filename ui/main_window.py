from PyQt6.QtWidgets import QMainWindow, QStackedWidget, QWidget, QHBoxLayout
from PyQt6.QtCore import pyqtSignal
from ui.login_page import LoginPage
from ui.dashboard_page import DashboardPage
from ui.deposit_page import DepositPage
from ui.withdraw_page import WithdrawPage
from ui.transfer_page import TransferPage
from ui_components.sidebar import Sidebar
from app.app_config import THEME_PATH, APP_TITLE, WINDOW_SIZE

class MainApp(QWidget):
    logout = pyqtSignal()

    def __init__(self, user):
        super().__init__()
        self.user = user
        self.init_ui()

    def init_ui(self):
        layout = QHBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # Sidebar
        self.sidebar = Sidebar()
        self.sidebar.page_selected.connect(self.switch_page)
        layout.addWidget(self.sidebar)

        # Content Area
        self.stack = QStackedWidget()
        
        # Initialize Pages
        self.dashboard = DashboardPage(self.user)
        self.dashboard.request_switch_page.connect(self.switch_page)
        
        self.deposit = DepositPage(self.user)
        self.deposit.transactionSuccess.connect(lambda: self.switch_page(0))
        
        self.withdraw = WithdrawPage(self.user)
        self.withdraw.transactionSuccess.connect(lambda: self.switch_page(0))
        
        self.transfer = TransferPage(self.user)
        self.transfer.transactionSuccess.connect(lambda: self.switch_page(0))

        self.stack.addWidget(self.dashboard) # 0
        self.stack.addWidget(self.deposit)   # 1
        self.stack.addWidget(self.withdraw)  # 2
        self.stack.addWidget(self.transfer)  # 3

        layout.addWidget(self.stack)
        self.setLayout(layout)

    def switch_page(self, index):
        if index == -1:
            self.logout.emit()
        else:
            self.sidebar.set_active_index(index)
            self.stack.setCurrentIndex(index)
            # Optional: refresh data on page switch
            if index == 0:
                self.dashboard.refresh_data()

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(APP_TITLE)
        self.resize(*WINDOW_SIZE)
        
        self.stack = QStackedWidget()
        self.setCentralWidget(self.stack)

        self.login_page = LoginPage()
        self.login_page.loginSuccess.connect(self.show_main_app)
        self.stack.addWidget(self.login_page)

        self.load_theme()

    def load_theme(self):
        try:
            with open(THEME_PATH, "r") as f:
                self.setStyleSheet(f.read())
        except Exception as e:
            print(f"Failed to load theme: {e}")

    def show_main_app(self, user):
        self.main_app = MainApp(user)
        self.main_app.logout.connect(self.logout)
        self.stack.addWidget(self.main_app)
        self.stack.setCurrentWidget(self.main_app)

    def logout(self):
        self.stack.removeWidget(self.main_app)
        self.main_app.deleteLater()
        self.main_app = None
        self.stack.setCurrentWidget(self.login_page)
