"""Exemplo simples em Python 3.12."""


def main() -> None:
    print("Hello from Python 3.12!")
    import sys

    print(f"Python version: {sys.version}")
    print(f"Version info: {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}")


if __name__ == "__main__":
    main()
