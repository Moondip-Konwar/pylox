import sys

if __name__ == "__main__":
    if len(sys.argv) > 2:
        print("Usage: lox [script]")
    elif len(sys.argv) == 2:
        print(f"Run script: {sys.argv[1]}")
    else:
        print("Run REPL")

