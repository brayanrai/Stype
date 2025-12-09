import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QGridLayout

class Keyboard(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle('SType')
        self.setGeometry(100, 100, 500, 300)

        vbox = QVBoxLayout()

        self.textbox = QLineEdit(self)
        self.textbox.setFixedHeight(40)
        vbox.addWidget(self.textbox)
        self.suggestions_layout = QGridLayout()
        vbox.addLayout(self.suggestions_layout)
        keyboard_layout = [
            ['q', 'w', 'e', 'r', 't', 'y', 'u', 'i', 'o', 'p'],
            ['a', 's', 'd', 'f', 'g', 'h', 'j', 'k', 'l'],
            ['z', 'x', 'c', 'v', 'b', 'n', 'm'],
            ['Space', 'Caps Lock', 'Backspace']
        ]

        grid_layout = QGridLayout()
        for i, row in enumerate(keyboard_layout):
            for j, key in enumerate(row):
                button = QPushButton(key, self)
                if key == 'Space':
                    button.clicked.connect(lambda _, ch=' ' : self.on_click(ch))
                elif key == 'Caps Lock':
                    button.clicked.connect(self.toggle_caps_lock)
                elif key == 'Backspace':
                    button.clicked.connect(self.on_backspace)
                else:
                    button.clicked.connect(lambda _, ch=key: self.on_click(ch))
                    button.setAutoRepeat(True)
                grid_layout.addWidget(button, i, j)
        vbox.addLayout(grid_layout)
        self.setLayout(vbox)

        # Load words from a text file
        self.words = self.load_words_from_file("X:/Drive 1/B. Tech University/final reports for external practicals/Minor project/words.txt")

        self.caps_lock = False
        self.textbox.textChanged.connect(self.on_text_changed)

    def load_words_from_file(self, file_path):
        with open(file_path, 'r') as file:
            words = file.read().splitlines()
        return words

    def on_click(self, key):
        current_text = self.textbox.text()
        new_text = current_text + key if key != ' ' else current_text + ' '

        self.textbox.setText(new_text)
        self.update_suggestions(new_text)

    def on_backspace(self):
        current_text = self.textbox.text()
        new_text = current_text[:-1]
        self.textbox.setText(new_text)
        self.update_suggestions(new_text)

    def toggle_caps_lock(self):
        self.caps_lock = not self.caps_lock
        for button in self.findChildren(QPushButton):
            if button.text().isalpha():
                if self.caps_lock:
                    button.setText(button.text().upper())
                else:
                    button.setText(button.text().lower())

    def update_suggestions(self, entered_text):
        suggestions = [word for word in self.words if word.startswith(entered_text.lower())][:4]
        for i in reversed(range(self.suggestions_layout.count())):
            self.suggestions_layout.itemAt(i).widget().deleteLater()

        for i, word in enumerate(suggestions):
            suggestion_button = QPushButton(word, self)
            suggestion_button.clicked.connect(lambda _, word=word: self.on_suggestion_click(word))
            self.suggestions_layout.addWidget(suggestion_button, i // 4, i % 4)

    def on_suggestion_click(self, word):
        current_text = self.textbox.text()
        words = current_text.split()
        if len(words) > 1:
            # Remove the previous word
            current_text = ' '.join(words[:-1]) + ' ' + word
        else:
            current_text = word
        
        self.textbox.setText(current_text)
        self.update_suggestions('')
        self.textbox.setFocus()  # Keep the textbox active after selecting a suggestion

    def on_text_changed(self):
        current_text = self.textbox.text()
        words = current_text.split()
        if words:
            last_word = words[-1]
            self.update_suggestions(last_word)
        else:
            self.update_suggestions('')

def main():
    app = QApplication(sys.argv)
    window = Keyboard()
    window.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()
