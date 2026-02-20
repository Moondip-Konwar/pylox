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

KEYWORDS = {
    "and": TokenType.AND,
    "or": TokenType.OR,
    "class": TokenType.CLASS,
    "super": TokenType.SUPER,
    "this": TokenType.THIS,
    "fun": TokenType.FUN,
    "return": TokenType.RETURN,
    "if": TokenType.IF,
    "else": TokenType.ELSE,
    "true": TokenType.TRUE,
    "false": TokenType.FALSE,
    "nil": TokenType.NIL,
    "for": TokenType.FOR,
    "while": TokenType.WHILE,
    "print": TokenType.PRINT,
    "var": TokenType.VAR,
}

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

    def match(self, expected: str):
        if self.is_at_end():
            return False
        if self.source[self.current] != expected:
            return False
        
        self.current += 1
        return True

    def peek(self) -> str:
        if self.is_at_end():
            return '\0'
        return self.source[self.current]

    def string(self):

        # Advance till the end of the string
        while self.peek() != '"' and not self.is_at_end():
            if self.peek() == '\n':
                self.line += 1
            self.advance()

        if self.is_at_end():
            Lox.error(self.line, "Unterminated string.")
            return

        # The closing "
        self.advance()

        value: str = self.source[self.start + 1: self.current - 1]
        self.add_token(TokenType.STRING, value)

    def peek_next(self) -> str:
        if self.current + 1 >= len(self.source):
            return '\0'
        return self.source[self.current + 1]

    def number(self):
        while self.peek().isdigit():
            self.advance()

        # Look for fractional part
        if self.peek() == '.' and self.peek_next().isdigit():
            # Consume the .
            self.advance()

            while self.peek().isdigit():
                self.advance()

        self.add_token(TokenType.NUMBER, float(self.source[self.start: self.current]))
        
    def identifier(self):
        while self.peek().isalnum():
            self.advance()

        text = self.source[self.start: self.current]
        tokentype = KEYWORDS.get(text, TokenType.IDENTIFIER)
        self.add_token(tokentype, text)


    def scan_token(self):
        c: str = self.advance()
        match c:
            # Single chars
            case '(':
                self.add_token(TokenType.LEFT_PAREN, None)
            case ')':
                self.add_token(TokenType.RIGHT_PAREN, None)
            case '{':
                self.add_token(TokenType.LEFT_BRACE, None)
            case '}':
                self.add_token(TokenType.RIGHT_BRACE, None)
            case ',':
                self.add_token(TokenType.COMMA, None)
            case '.':
                self.add_token(TokenType.DOT, None)
            case '-':
                self.add_token(TokenType.MINUS, None)
            case '+':
                self.add_token(TokenType.PLUS, None)
            case ';':
                self.add_token(TokenType.SEMICOLON, None)
            case '*':
                self.add_token(TokenType.STAR, None)
            case '/':
                # In case of comments like: // This is a comment
                if self.match('/'):
                    while self.peek() != '\n' and not self.is_at_end():
                        self.advance()
                else:
                    self.add_token(TokenType.SLASH, None)

            # Double chars
            case '!':
                self.add_token(TokenType.BANG_EQUAL if self.match('=') else TokenType.BANG, None)
            case '=':
                self.add_token(TokenType.EQUAL_EQUAL if self.match('=') else TokenType.EQUAL, None)
            case '<':
                self.add_token(TokenType.GREATER_EQUAL if self.match('=') else TokenType.GREATER, None)
            case '>':
                self.add_token(TokenType.LESS_EQUAL if self.match('=') else TokenType.LESS, None)

            # Multi chars
            case '"':
                self.string()

            # Newlines, whitespaces, etc
            case ' ':
                pass
            case '\r':
                pass
            case '\t':
                pass
            case '\n':
                self.line += 1

            # Default: Number, Identifier, Error
            case _:
                if c.isdigit():
                    self.number()
                elif c.isalpha():
                    self.identifier()
                else:
                    Lox.error(self.line, f"Unexpected character: {c}")


            

