from src.config import load_configuration
from src.gui import ShellEmulator


def main():
    config = load_configuration()
    app = ShellEmulator(
        vfs_path=config["vfs_path"],
        script_path=config["script_path"]
    )
    app.run()


if __name__ == "__main__":
    main()