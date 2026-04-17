import subprocess
import time
import os
import tempfile
import pyautogui
from docx import Document

def test_word_document_creation():
    """
    Простой автотест для MS Word: создание документа, ввод текста, сохранение и проверка.
    """
    # Настройка путей
    word_path = r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE"  # Измените при необходимости
    temp_dir = tempfile.gettempdir()
    file_name = "test_document.docx"
    file_path = os.path.join(temp_dir, file_name)
    input_text = "Данный документ создан автоматически для проверки функционала продукта"

    # Запуск MS Word
    word_process = subprocess.Popen([word_path])
    try:
        # Ожидание загрузки приложения
        time.sleep(5)

        # Создание нового документа (Ctrl+N)
        pyautogui.hotkey('ctrl', 'n')
        time.sleep(2)

        # Ввод текста
        pyautogui.write(input_text, interval=0.05)
        time.sleep(1)

        # Сохранение документа (Ctrl+S)
        pyautogui.hotkey('ctrl', 's')
        time.sleep(2)  # Ожидание диалога сохранения

        # Ввод пути и имени файла, затем подтверждение
        pyautogui.write(file_path, interval=0.05)
        pyautogui.press('enter')
        time.sleep(2)  # Ожидание завершения сохранения

        # Закрытие приложения (Alt+F4)
        pyautogui.hotkey('alt', 'f4')
        time.sleep(2)

    finally:
        # Гарантируем завершение процесса Word даже при ошибке
        if word_process.poll() is None:  # Если процесс еще запущен
            word_process.terminate()
            word_process.wait(timeout=5)

    # Проверка сохраненного документа
    assert os.path.exists(file_path), f"Файл не создан: {file_path}"
    doc = Document(file_path)
    assert len(doc.paragraphs) > 0, "Документ пуст"
    assert doc.paragraphs[0].text.strip() == input_text, \
        f"Текст не совпадает. Ожидалось: '{input_text}', получено: '{doc.paragraphs[0].text.strip()}'"

    # Очистка
    os.remove(file_path)
    print("Тест успешно пройден.")

if __name__ == "__main__":
    test_word_document_creation()