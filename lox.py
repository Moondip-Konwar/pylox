import sys

class Lox:
    had_error = False
    def __init__(self) -> None:
        if len(sys.argv) > 2:
            print("Usage: python3 lox.py [script]")
        elif len(sys.argv) == 2:
            Lox.run_file(sys.argv[1])
        else:
            Lox.run_prompt()

    @staticmethod
    def run_file(path: str):
        with open(path, 'r') as file:
            Lox.run(file.read())
        if Lox.had_error:
            exit(65)

    @staticmethod
    def run_prompt():
        while True:
            line = input("> ")
            if not line:
                break
            Lox.run(line)
            Lox.had_error = False

    @staticmethod
    def run(source: str):
        from scanner import Scanner
        scanner = Scanner(source)
        scanner.scan_tokens()
        print(scanner.tokens)

    @staticmethod
    def error(line: int, message: str):
        Lox.report(line, "", message)

    @staticmethod 
    def report(line: int, where: str, message: str):
        print(f"[line: {line}] Error {where}: {message}")
        Lox.had_error = True



if __name__ == "__main__":
    Lox()

