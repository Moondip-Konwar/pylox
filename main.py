import sys

def run_script(path: str):
    with open(path, 'r') as file:
        print(file.readlines())

def run_prompt():
    while True:
        line = input("> ")
        if not line:
            break

if __name__ == "__main__":
    if len(sys.argv) > 2:
        print("Usage: lox [script]")
    elif len(sys.argv) == 2:
        run_script(sys.argv[1])
    else:
        run_prompt()

