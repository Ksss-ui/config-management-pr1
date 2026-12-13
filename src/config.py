import argparse
import tomllib


def parse_cli_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Эмулятор оболочки ОС")
    parser.add_argument("--vfs", type=str)
    parser.add_argument("--script", type=str)
    parser.add_argument("--config", type=str)
    return parser.parse_args()


def load_configuration() -> dict:
    args = parse_cli_args()
    
    vfs_path = args.vfs
    script_path = args.script

    if args.config:
        try:
            with open(args.config, "rb") as f:
                config_data = tomllib.load(f)
                if "vfs_path" in config_data:
                    vfs_path = config_data["vfs_path"]
                if "script_path" in config_data:
                    script_path = config_data["script_path"]
        except FileNotFoundError:
            print(f"Ошибка: Файл конфигурации {args.config} не найден.")
        except tomllib.TOMLDecodeError:
            print(f"Ошибка: Неверный формат {args.config}.")

    final_config = {
        "vfs_path": vfs_path if vfs_path else "default_vfs",
        "script_path": script_path
    }

    print("[DEBUG] Итоговая конфигурация:")
    print(f"  VFS path:    {final_config['vfs_path']}")
    print(f"  Script path: {final_config['script_path']}")
    print(f"  Config path: {args.config}")
    
    return final_config