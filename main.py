import tkinter as tk
from todo_view import TodoApp

def main():
    """Главная функция для запуска приложения"""
    root = tk.Tk()
    app = TodoApp(root)
    
    # Центрирование окна на экране
    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - (root.winfo_width() // 2)
    y = (root.winfo_screenheight() // 2) - (root.winfo_height() // 2)
    root.geometry(f"+{x}+{y}")
    
    root.mainloop()

if __name__ == "__main__":
    main()