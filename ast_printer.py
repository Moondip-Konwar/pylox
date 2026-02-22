from expr import Expr, Binary, Grouping, Literal, Unary

class AstPrinter:
    def print(self, expr: Expr) -> str:
        return expr.accept(self)

    # Visitor methods
    def visit_binary(self, expr: Binary) -> str:
        return self.parenthesize(expr.operator.lexeme, expr.left, expr.right)

    def visit_grouping(self, expr: Grouping) -> str:
        return self.parenthesize("group", expr.expression)

    def visit_literal(self, expr: Literal) -> str:
        if expr.value is None:
            return "nil"
        return str(expr.value)

    def visit_unary(self, expr: Unary) -> str:
        return self.parenthesize(expr.operator.lexeme, expr.right)

    # Helper
    def parenthesize(self, name: str, *exprs: Expr) -> str:
        parts = [f"({name}"]
        for expr in exprs:
            parts.append(" ")
            parts.append(expr.accept(self))
        parts.append(")")
        return "".join(parts)



if __name__ == '__main__':
    from token_class import Token
    from token_types import TokenType  
    expression: Expr  = Binary(
        Unary(
            Token(TokenType.MINUS, '-', None, 1),
            Literal(123)
        ),
        Token(TokenType.STAR, '*', None, 1),
        Grouping(
            Literal(45.67)
        )

    )

    print(AstPrinter().print(expression))
