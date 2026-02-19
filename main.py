import sys

class Lox:
    def __init__(self) -> None:
        if len(sys.argv) > 2:
            print("Usage: lox [script]")
        elif len(sys.argv) == 2:
            self.run_script(sys.argv[1])
        else:
            self.run_prompt()
    def run_script(self, path: str):
        with open(path, 'r') as file:
            print(file.readlines())

    def run_prompt(self):
        while True:
            line = input("> ")
            if not line:
                break

if __name__ == "__main__":
    Lox()

