from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, 
                             QMessageBox, QFrame)
from core.transaction_service import TransactionService
from PyQt6.QtCore import pyqtSignal, Qt

class WithdrawPage(QWidget):
    transactionSuccess = pyqtSignal()

    def __init__(self, user):
        super().__init__()
        self.user = user
        self.service = TransactionService()
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        card = QFrame()
        card.setObjectName("Card")
        card.setFixedWidth(400)
        card_layout = QVBoxLayout(card)
        card_layout.setSpacing(20)
        card_layout.setContentsMargins(40, 40, 40, 40)

        title = QLabel("Withdraw Funds")
        title.setObjectName("Heading")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        card_layout.addWidget(title)

        self.amount_input = QLineEdit()
        self.amount_input.setPlaceholderText("Amount")
        card_layout.addWidget(self.amount_input)

        btn = QPushButton("Withdraw")
        btn.clicked.connect(self.process_withdraw)
        card_layout.addWidget(btn)

        layout.addWidget(card)
        self.setLayout(layout)

    def process_withdraw(self):
        try:
            amount = float(self.amount_input.text())
            success, msg = self.service.withdraw(self.user.id, amount)
            if success:
                QMessageBox.information(self, "Success", msg)
                self.amount_input.clear()
                self.transactionSuccess.emit()
            else:
                QMessageBox.warning(self, "Error", msg)
        except ValueError:
            QMessageBox.warning(self, "Error", "Invalid amount")
