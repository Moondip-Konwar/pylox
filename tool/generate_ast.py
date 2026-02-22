import sys

class GenerateAst:
    def __init__(self, args: list) -> None:
        if len(args) != 2:
            print("Usage: python3 generate_ast.py <output directory>")
            exit(64)

        output_dir: str = args[1]
        self.define_ast(output_dir, "Expr", [
        "Binary : Expr left, Token operator, Expr right",
        "Grouping : Expr expression",
        "Literal : object value",
        "Unary : Token operator, Expr right"
        ]);

    @staticmethod
    def define_ast(output_dir: str, base_name: str, types: list[str]) -> None:
        path: str = f"{output_dir}/{base_name.lower()}.py"
        with open(path, 'w') as file:
            file.write(f'class {base_name}:\n    def accept(self, visitor):\n        raise NotImplementedError()')


        GenerateAst.define_visitor(path, base_name, types)

        for c_type in types: # Using 'c_type' instead of 'type' because 'type' is a reserved keyword
            class_name: str = c_type.split(":")[0].strip()
            fields: str = c_type.split(":")[1].strip()

            GenerateAst.define_type(path, base_name, class_name, fields)

    @staticmethod
    def define_visitor(path: str, base_name: str, types: list[str]):
        with open(path, 'a') as file:
            file.write("\n\nclass Visitor:")
            for c_type in types:
                type_name: str = c_type.split(":")[0].strip()
                file.write(f'\n    def visit_{type_name.lower()}(self, expr: {base_name}):\n        raise NotImplementedError()\n')

    @staticmethod 
    def define_type(path: str, base_name: str, class_name: str, field_list: str):
        # Will be taking Binary class as an example
        fields = field_list.split(', ') # ['Expr left', 'Token operator', 'Expr right']
        lines: list[str] = []

        with open(path, 'a') as file:

            # class Binary(Expr):
            lines.append(f"\n\nclass {class_name}({base_name}):")

            # def __init__(left: Expr, operator: Token, right: Expr):
            args: list[str] = [] # ['left: Expr', 'Token: operator', 'right: Expr']
            for field in fields:
                arg: list[str] = field.split(' ') # [Expr, left]
                arg.reverse() # [left, Expr]
                args.append(': '.join(arg)) # 'left: Expr'
            lines.append(f"\n    def __init__(self, { ','.join(args) }):")

            # self.left = left
            # self.operator = operator
            # self.right = right
            for field in fields:
                typ: str = field.split(' ')[0] # Expr
                name: str = field.split(' ')[1] # left
                lines.append(f'\n        self.{name}: {typ} = {name}')

            lines.append(f'\n\n    def accept(self, visitor: Visitor):\n        return visitor.visit_{class_name.lower()}(self)')

            file.writelines(lines)


if __name__ == '__main__':
    GenerateAst(sys.argv)
