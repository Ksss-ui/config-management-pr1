"""Модуль графического интерфейса эмулятора."""
import tkinter as tk
from tkinter import scrolledtext

MAX_ARGS_COUNT = 1

class ShellEmulator:


    def __init__(self, vfs_name: str):
        self.root = tk.Tk()
        # Требование 2: Заголовок окна содержит имя VFS
        self.root.title(f"Эмулятор - [{vfs_name}]")
        self.root.geometry("600x400")

        self._setup_ui()

    def _setup_ui(self):
        input_frame = tk.Frame(self.root)
        input_frame.pack(side=tk.BOTTOM, fill=tk.X, padx=5, pady=5)
        
        self.input_entry = tk.Entry(input_frame, bg="white", fg="black")
        self.input_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        self.output_area = scrolledtext.ScrolledText(
            self.root, wrap=tk.WORD, state='disabled'
        )
        self.output_area.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=5, pady=5)

        self.input_entry.focus_set()
        
        self.input_entry.bind("<Return>", self._on_enter)

        self._print_to_console("Добро пожаловать в эмулятор оболочки!")

    def run(self):
        self.root.mainloop()

    def _print_to_console(self, text: str):
        self.output_area.config(state='normal')
        self.output_area.insert(tk.END, text + "\n")
        self.output_area.config(state='disabled')
        self.output_area.see(tk.END)

    def _on_enter(self, event):
        user_input = self.input_entry.get().strip()
        if not user_input:
            return

        self._print_to_console(f"> {user_input}")
        self.input_entry.delete(0, tk.END)
        
        self._process_command(user_input)

    def _process_command(self, user_input: str):
        parts = user_input.split()
        if not parts:
            return
        
        cmd = parts[0]
        args = parts[1:]

        if cmd == "exit":
            self.root.destroy()
        elif cmd == "ls" or cmd == "cd":
            self._handle_stub(cmd, args)
        else:
            self._print_to_console(f"bash: {cmd}: command not found")

    def _handle_stub(self, cmd: str, args: list):
        if len(args) > MAX_ARGS_COUNT:
            self._print_to_console(f"{cmd}: too many arguments")
            return

        args_str = " ".join(args)
        self._print_to_console(f"Вызов заглушки: {cmd} {args_str}".strip())