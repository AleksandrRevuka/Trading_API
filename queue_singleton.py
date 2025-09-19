import os

structure = {
    "src": {
        "config": ["config.json", ".env"],
        "common": {
            "exceptions": ["__init__.py"],
            "interfaces": ["__init__.py"],
            "protocols": ["__init__.py"],
            "utils": ["__init__.py", "logger.py", "config_loader.py", "color_message.py"]
        },
        "trading": {
            "clients": ["__init__.py", "base_client.py", "gate_client.py", "bybit_client.py"],
            "services": ["__init__.py", "position_service.py", "order_service.py", "averaging_service.py", "tp_service.py"],
            "domain": ["__init__.py", "models.py", "schemas.py"],
            "bus": ["__init__.py", "message_bus.py", "queue_singleton.py"],
            "bootstrap": ["__init__.py", "bootstrap.py"]
        },
        "api": ["__init__.py", "main.py", "routes.py"]
    }
}

def create_structure(base_path, struct):
    for name, content in struct.items():
        path = os.path.join(base_path, name)
        os.makedirs(path, exist_ok=True)
        if isinstance(content, dict):
            create_structure(path, content)
        elif isinstance(content, list):
            for f in content:
                open(os.path.join(path, f), "a").close()

if __name__ == "__main__":
    create_structure(".", structure)
    print("Структура src створена ✅")
