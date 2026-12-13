import tkinter as tk
from tkinter import scrolledtext
from pathlib import Path

MAX_ARGS_COUNT = 1


class ShellEmulator:

    def __init__(self, vfs_path: str, script_path: str):
        self.root = tk.Tk()
        vfs_name = Path(vfs_path).stem if vfs_path else "default"
        self.root.title(f"Эмулятор - [{vfs_name}]")
        self.root.geometry("600x400")
        self.script_path = script_path
        self._setup_ui()
        if self.script_path:
            self._run_startup_script()

    def _setup_ui(self):
        input_frame = tk.Frame(self.root)
        input_frame.pack(side=tk.BOTTOM, fill=tk.X, padx=5, pady=5)
        
        self.input_entry = tk.Entry(input_frame, bg="white", fg="black")
        self.input_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.input_entry.bind("<Return>", self._on_enter)
        self.input_entry.focus_set()
        
        self.output_area = scrolledtext.ScrolledText(
            self.root, wrap=tk.WORD, state='disabled'
        )
        self.output_area.pack(
            side=tk.TOP, fill=tk.BOTH, expand=True, padx=5, pady=5
        )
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

    def _process_command(self, user_input: str) -> bool:
        parts = user_input.split()
        if not parts:
            return True
        cmd = parts[0]
        args = parts[1:]

        if cmd == "exit":
            self.root.destroy()
            return True
        elif cmd in ["ls", "cd"]:
            return self._handle_stub(cmd, args)
        else:
            self._print_to_console(f"bash: {cmd}: command not found")
            return False

    def _handle_stub(self, cmd: str, args: list) -> bool:
        if len(args) > MAX_ARGS_COUNT:
            self._print_to_console(f"{cmd}: too many arguments")
            return False
        args_str = " ".join(args)
        self._print_to_console(f"Вызов заглушки: {cmd} {args_str}".strip())
        return True

    def _run_startup_script(self):
        try:
            with open(self.script_path, "r", encoding="utf-8") as file:
                lines = file.readlines()
        except FileNotFoundError:
            self._print_to_console(
                f"Ошибка: Скрипт {self.script_path} не найден."
            )
            return

        self._print_to_console(f"--- Запуск скрипта: {self.script_path} ---")
        for line in lines:
            command = line.strip()
            if not command:
                continue
            
            self._print_to_console(f"> {command}")
            is_success = self._process_command(command)
            
            if not is_success:
                self._print_to_console("--- Скрипт остановлен (ошибка) ---")
                break
        else:
            self._print_to_console("--- Скрипт успешно завершен ---")