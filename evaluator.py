from ast_nodes import NumberNode, BinOpNode, UnaryOpNode
from lexer import TokenType

class EvaluatorError(Exception):
    pass

class NodeVisitor:
    def visit(self, node):
        method_name = f'visit_{type(node).__name__}'
        visitor = getattr(self, method_name, self.generic_visit)
        return visitor(node)

    def generic_visit(self, node):
        raise Exception(f'No visit_{type(node).__name__} method')

class Evaluator(NodeVisitor):
    def visit_NumberNode(self, node):
        return node.value

    def visit_BinOpNode(self, node):
        left = self.visit(node.left)
        right = self.visit(node.right)
        
        if node.op.type == TokenType.PLUS:
            return left + right
        elif node.op.type == TokenType.MINUS:
            return left - right
        elif node.op.type == TokenType.MUL:
            return left * right
        elif node.op.type == TokenType.DIV:
            if right == 0:
                raise EvaluatorError("Division by zero")
            return left / right
        elif node.op.type == TokenType.POW:
            return left ** right

    def visit_UnaryOpNode(self, node):
        value = self.visit(node.expr)
        if node.op.type == TokenType.PLUS:
            return +value
        elif node.op.type == TokenType.MINUS:
            return -value

    def evaluate(self, tree):
        if tree is None:
            return None
        return self.visit(tree)
