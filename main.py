import sys
from PyQt6.QtWidgets import (
    QApplication,
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QHBoxLayout,
    QMessageBox
)


class CurrencyConverter(QWidget):
    def __init__(self):
        super().__init__()

        self.rates = {
            "USD": 1,
            "EUR": 1.2,
            "KGS": 87
        }

        self.setWindowTitle("Конвертер валют")
        self.resize(400, 300)

        self.init_ui()

    def init_ui(self):
        main_layout = QVBoxLayout()

        self.label = QLabel("Введите сумму (USD):")
        self.amount_input = QLineEdit()

        self.result_label = QLabel("Результат:")

        self.kgs_button = QPushButton("Конвертировать в KGS")
        self.eur_button = QPushButton("Конвертировать в EUR")
        self.clear_button = QPushButton("Очистить")

        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(self.kgs_button)
        buttons_layout.addWidget(self.eur_button)

        main_layout.addWidget(self.label)
        main_layout.addWidget(self.amount_input)
        main_layout.addLayout(buttons_layout)
        main_layout.addWidget(self.clear_button)
        main_layout.addWidget(self.result_label)

        self.setLayout(main_layout)

        self.kgs_button.clicked.connect(self.convert_to_kgs)
        self.eur_button.clicked.connect(self.convert_to_eur)
        self.clear_button.clicked.connect(self.clear_fields)

    def convert(self, target_currency):
        try:
            amount = float(self.amount_input.text())

            result = amount * (
                self.rates[target_currency] / self.rates["USD"]
            )

            self.result_label.setText(
                f"Результат: {result:.2f} {target_currency}"
            )

        except ValueError:
            QMessageBox.warning(
                self,
                "Ошибка",
                "Введите корректное число!"
            )

    def convert_to_kgs(self):
        self.convert("KGS")

    def convert_to_eur(self):
        self.convert("EUR")

    def clear_fields(self):
        self.amount_input.clear()
        self.result_label.setText("Результат:")


if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = CurrencyConverter()
    window.show()

    sys.exit(app.exec())