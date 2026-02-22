class Expr:
    def accept(self, visitor):
        raise NotImplementedError()

class Visitor:
    def visit_binary(self, expr: Expr):
        raise NotImplementedError()

    def visit_grouping(self, expr: Expr):
        raise NotImplementedError()

    def visit_literal(self, expr: Expr):
        raise NotImplementedError()

    def visit_unary(self, expr: Expr):
        raise NotImplementedError()


class Binary(Expr):
    def __init__(self, left: Expr,operator: Token,right: Expr):
        self.left: Expr = left
        self.operator: Token = operator
        self.right: Expr = right

    def accept(self, visitor: Visitor):
        return visitor.visit_binary(self)

class Grouping(Expr):
    def __init__(self, expression: Expr):
        self.expression: Expr = expression

    def accept(self, visitor: Visitor):
        return visitor.visit_grouping(self)

class Literal(Expr):
    def __init__(self, value: object):
        self.value: object = value

    def accept(self, visitor: Visitor):
        return visitor.visit_literal(self)

class Unary(Expr):
    def __init__(self, operator: Token,right: Expr):
        self.operator: Token = operator
        self.right: Expr = right

    def accept(self, visitor: Visitor):
        return visitor.visit_unary(self)