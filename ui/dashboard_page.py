from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QLabel, QTableWidget, 
                             QTableWidgetItem, QHeaderView, QHBoxLayout, QPushButton, QFrame, QGridLayout)
from PyQt6.QtGui import QColor
from core.transaction_service import TransactionService
from ui_components.cards import StatCard
from PyQt6.QtCore import Qt, pyqtSignal

class DashboardPage(QWidget):
    request_switch_page = pyqtSignal(int) # Signal to request main window to switch tabs

    def __init__(self, user):
        super().__init__()
        self.user = user
        self.service = TransactionService()
        self.init_ui()
        self.refresh_data()

    def init_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(30, 30, 30, 30)
        layout.setSpacing(25)

        # 1. Header Section
        header_layout = QVBoxLayout() # Changed to VBox to stack name and acc num
        
        # Name
        self.welcome_label = QLabel(f"Hello, {self.user.username} 👋")
        self.welcome_label.setStyleSheet("font-size: 28px; font-weight: bold; color: #FFFFFF;")
        header_layout.addWidget(self.welcome_label)

        # Account Number
        self.acc_num_label = QLabel("Account: Loading...")
        self.acc_num_label.setObjectName("Subheading")
        self.acc_num_label.setStyleSheet("color: #00E5FF; font-size: 16px;")
        header_layout.addWidget(self.acc_num_label)

        # Container for header + refresh (Horizontal)
        top_bar = QHBoxLayout()
        top_bar.addLayout(header_layout)
        top_bar.addStretch()
        
        # Refresh Button
        refresh_btn = QPushButton("Refresh")
        refresh_btn.setFixedWidth(100)
        refresh_btn.clicked.connect(self.refresh_data)
        top_bar.addWidget(refresh_btn)
        
        layout.addLayout(top_bar)

        # 2. Stats Row (Total Balance, Income, Expense)
        stats_layout = QHBoxLayout()
        stats_layout.setSpacing(20)
        
        self.card_balance = StatCard("Total Balance", "$", "#00E5FF") # Cyan
        self.card_income = StatCard("Total Income", "$", "#00C853")   # Green
        self.card_expense = StatCard("Total Expense", "$", "#FF3D00") # Red
        
        stats_layout.addWidget(self.card_balance)
        stats_layout.addWidget(self.card_income)
        stats_layout.addWidget(self.card_expense)
        stats_layout.addStretch() # Push cards to left
        
        layout.addLayout(stats_layout)

        # 3. Quick Actions
        action_label = QLabel("Quick Actions")
        action_label.setObjectName("Subheading")
        layout.addWidget(action_label)

        action_layout = QHBoxLayout()
        action_layout.setSpacing(15)
        
        btn_deposit = QPushButton("Deposit")
        btn_deposit.clicked.connect(lambda: self.request_switch_page.emit(1))
        
        btn_withdraw = QPushButton("Withdraw")
        btn_withdraw.setIconSize(self.size()) # Placeholder for icon
        btn_withdraw.clicked.connect(lambda: self.request_switch_page.emit(2))
        
        btn_transfer = QPushButton("Transfer")
        btn_transfer.clicked.connect(lambda: self.request_switch_page.emit(3))

        action_layout.addWidget(btn_deposit)
        action_layout.addWidget(btn_withdraw)
        action_layout.addWidget(btn_transfer)
        action_layout.addStretch()

        layout.addLayout(action_layout)

        # 4. Recent Transactions
        trans_label = QLabel("Recent Transactions")
        trans_label.setObjectName("Subheading")
        layout.addWidget(trans_label)

        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID", "Type", "Amount", "Date"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.verticalHeader().setVisible(False)
        self.table.setAlternatingRowColors(True)
        self.table.setStyleSheet("border: none;") # Cleaner look
        
        layout.addWidget(self.table)

        self.setLayout(layout)

    def refresh_data(self):
        # Update Balance & Stats
        account = self.service.get_user_account(self.user.id)
        if account:
            self.acc_num_label.setText(f"Account #: {account.account_number}")
            self.card_balance.set_value(account.balance)
            
            # Update Income/Expense Stats
            stats = self.service.get_account_stats(account.id)
            self.card_income.set_value(stats['income'])
            self.card_expense.set_value(stats['expense'])
            
            # Update Transactions Table
            transactions = self.service.get_transactions(account.id)
            self.table.setRowCount(len(transactions))
            for i, t in enumerate(transactions):
                # ID
                self.table.setItem(i, 0, QTableWidgetItem(str(t.id)))
                
                # Type
                type_item = QTableWidgetItem(t.transaction_type.replace('_', ' '))
                type_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                self.table.setItem(i, 1, type_item)
                
                # Amount
                amount_str = f"${t.amount:,.2f}"
                if t.transaction_type in ['DEPOSIT', 'TRANSFER_IN']:
                    amount_str = f"+ {amount_str}"
                    color = QColor("#00C853") # Green
                else:
                    amount_str = f"- {amount_str}"
                    color = QColor("#FF3D00") # Red
                
                amount_item = QTableWidgetItem(amount_str)
                amount_item.setForeground(color)
                amount_item.setTextAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)
                self.table.setItem(i, 2, amount_item)
                
                # Date
                self.table.setItem(i, 3, QTableWidgetItem(str(t.timestamp)))
