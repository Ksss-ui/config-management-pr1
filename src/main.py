import argparse
from src.gui import ShellEmulator

def parse_arguments():
    parser = argparse.ArgumentParser(description="Эмулятор оболочки ОС")
    parser.add_argument(
        "--vfs", 
        type=str, 
        default="default_vfs", 
        help="Имя или путь к файлу VFS"
    )
    return parser.parse_args()

def main():
    args = parse_arguments()
    app = ShellEmulator(vfs_name=args.vfs)
    app.run()

if __name__ == "__main__":
    main()