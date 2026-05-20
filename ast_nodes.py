class AST:
    pass

class NumberNode(AST):
    def __init__(self, token):
        self.token = token
        self.value = token.value
        
class BinOpNode(AST):
    def __init__(self, left, op, right):
        self.left = left
        self.token = self.op = op
        self.right = right
        
class UnaryOpNode(AST):
    def __init__(self, op, expr):
        self.token = self.op = op
        self.expr = expr
