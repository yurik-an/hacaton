import subprocess
import time
import os
import tempfile
import pyautogui
from docx import Document

class WordApp:
    """Инкапсуляция взаимодействия с MS Word через pyautogui."""
    def __init__(self, word_path: str = r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE"):
        self.word_path = word_path
        self.proc = None

    def launch(self):
        """Запуск MS Word."""
        self.proc = subprocess.Popen([self.word_path])
        # Ожидание загрузки приложения
        time.sleep(5)

    def new_document(self):
        """Создание нового документа (Ctrl+N)."""
        pyautogui.hotkey('ctrl', 'n')
        time.sleep(2)  # Ожидание появления нового документа

    def type_text(self, text: str):
        """Ввод текста с задержкой между символами."""
        pyautogui.write(text, interval=0.05)
        time.sleep(1)

    def save_as(self, file_path: str):
        """Сохранение документа через диалог сохранения (Ctrl+S)."""
        pyautogui.hotkey('ctrl', 's')
        time.sleep(2)  # Ожидание диалога сохранения
        # Ввод пути и имени файла
        pyautogui.write(file_path, interval=0.05)
        pyautogui.press('enter')
        time.sleep(2)  # Ожидание завершения сохранения

    def close(self):
        """Закрытие приложения Word (Alt+F4)."""
        if self.proc:
            pyautogui.hotkey('alt', 'f4')
            time.sleep(2)
            self.proc = None

def test_create_and_save_word_document():
    """Тест-кейс TC01: создание и сохранение документа MS Word."""
    # Указываем путь для сохранения во временной директории
    temp_dir = tempfile.gettempdir()
    file_name = "test_document.docx"
    file_path = os.path.join(temp_dir, file_name)

    word = WordApp()
    try:
        word.launch()
        word.new_document()
        # Текст для ввода
        text = "Данный документ создан автоматически для проверки функционала продукта"
        word.type_text(text)
        word.save_as(file_path)
        word.close()
    except Exception as e:
        # Попытка закрыть Word в случае ошибки
        word.close()
        raise e

    # Программная проверка содержимого документа
    assert os.path.exists(file_path), f"Файл не найден: {file_path}"
    doc = Document(file_path)
    assert len(doc.paragraphs) > 0, "Документ не содержит абзацев"
    saved_text = doc.paragraphs[0].text.strip()
    assert saved_text == text, (
        f"Ожидался текст '{text}', но получено '{saved_text}'"
    )

    # Очистка временного файла
    os.remove(file_path)
    print("Тест TC01 успешно пройден.")

if __name__ == "__main__":
    test_create_and_save_word_document()