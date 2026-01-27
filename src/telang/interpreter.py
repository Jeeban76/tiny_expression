from .token import *
from .ast import *

class Interpreter:
    def visit(self, node):
        if isinstance(node, Num):
            return node.value

        if isinstance(node, BinOp):
            if node.op.type == PLUS:
                return self.visit(node.left) + self.visit(node.right)
            if node.op.type == MINUS:
                return self.visit(node.left) - self.visit(node.right)
            if node.op.type == MUL:
                return self.visit(node.left) * self.visit(node.right)
            if node.op.type == DIV:
                return self.visit(node.left) / self.visit(node.right)

        raise Exception("Invalid AST node")
