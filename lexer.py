from enum import Enum, auto

from main import Lox

class TokenType(Enum):

    # Single char tokens
    LEFT_PAREN = auto()
    RIGHT_PAREN = auto()
    LEFT_BRACE = auto()
    RIGHT_BRACE = auto()
    COMMA = auto()
    DOT = auto()
    MINUS = auto()
    PLUS = auto()
    SEMICOLON = auto()
    SLASH = auto()
    STAR = auto()

    # One or Two char tokens
    BANG = auto()
    BANG_EQUAL = auto()
    EQUAL = auto()
    EQUAL_EQUAL = auto()
    GREATER = auto()
    GREATER_EQUAL = auto()
    LESS = auto()
    LESS_EQUAL = auto()

    # Literals
    IDENTIFIER = auto()
    STRING = auto()
    NUMBER = auto()

    # Keywords
    AND = auto()
    OR = auto()
    CLASS = auto()
    SUPER = auto()
    THIS = auto()
    FUN = auto()
    RETURN = auto()
    IF = auto()
    ELSE = auto()
    TRUE = auto()
    FALSE = auto()
    NIL = auto()
    FOR = auto()
    WHILE = auto()
    PRINT = auto()
    VAR = auto()

    EOF = auto()

class Token:
    def __init__(self, type: TokenType, lexeme: str, literal: object, line: int) -> None:
        self.type = type
        self.lexeme = lexeme
        self.literal = literal
        self.line = line

    def to_string(self):
        return f"{self.type} {self.lexeme} {self.literal}"
    
    def __repr__(self) -> str: # Custom method
        return f"{self.type}({self.lexeme}, {self.literal})"

class Scanner:
    def __init__(self, source: str) -> None:
        self.source= source
        self.tokens: list[Token] = []
        self.start = 0
        self.current = 0
        self.line = 1

    def scan_tokens(self):
        while not self.is_at_end():
            self.start = self.current
            self.scan_token()

        self.tokens.append(Token(TokenType.EOF, "", None, self.line))

    def is_at_end(self) -> bool:
        return self.current >= len(self.source)

    def add_token(self, type: TokenType, literal: object):
        text = self.source[self.start:self.current]
        self.tokens.append(Token(type, text, literal, self.line))

    def advance(self):
        c = self.source[self.current]
        self.current += 1
        return c


    def scan_token(self):
        c = self.advance()
        if c == '(':
            self.add_token(TokenType.LEFT_PAREN, None)
        elif c == ')':
            self.add_token(TokenType.RIGHT_PAREN, None)
        elif c == '{':
            self.add_token(TokenType.LEFT_BRACE, None)
        elif c == '}':
            self.add_token(TokenType.RIGHT_BRACE, None)
        elif c == ',':
            self.add_token(TokenType.COMMA, None)
        elif c == '.':
            self.add_token(TokenType.DOT, None)
        elif c == '-':
            self.add_token(TokenType.MINUS, None)
        elif c == '+':
            self.add_token(TokenType.PLUS, None)
        elif c == ';':
            self.add_token(TokenType.SEMICOLON, None)
        elif c == '*':
            self.add_token(TokenType.STAR, None)
        else:
            Lox.error(self.line, f"Unexpected character: {c}")
            

