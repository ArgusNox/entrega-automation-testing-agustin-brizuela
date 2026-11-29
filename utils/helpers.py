import os


def get_env(name, default):
    """Lee una variable de entorno; si no existe, usa el valor por defecto."""
    return os.getenv(name, default)
