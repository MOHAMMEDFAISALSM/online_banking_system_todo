from PyQt6.QtWidgets import QFrame, QLabel, QVBoxLayout, QGraphicsDropShadowEffect
from PyQt6.QtGui import QColor

class StatCard(QFrame):
    def __init__(self, title, amount_prefix="$", color="#00E5FF"):
        super().__init__()
        self.amount_prefix = amount_prefix
        self.setObjectName("Card")
        self.setFixedWidth(280) # Fixed width for uniformity
        
        # Layout
        layout = QVBoxLayout()
        layout.setSpacing(5)
        
        # Title
        lbl_title = QLabel(title)
        lbl_title.setObjectName("Subheading")
        lbl_title.setStyleSheet("color: #AAAAAA; font-size: 14px;")
        
        # Amount
        self.lbl_amount = QLabel("0.00")
        self.lbl_amount.setObjectName("Heading")
        self.lbl_amount.setStyleSheet(f"font-size: 28px; color: {color};")
        
        layout.addWidget(lbl_title)
        layout.addWidget(self.lbl_amount)
        self.setLayout(layout)
        
        # Shadow Effect (Subtle glow)
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(15)
        shadow.setColor(QColor(color))
        shadow.setOffset(0, 0)
        # self.setGraphicsEffect(shadow) # Optional: Can be heavy on performance, enable if needed

    def set_value(self, value):
        self.lbl_amount.setText(f"{self.amount_prefix} {value:,.2f}")
