from token_types import TokenType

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
