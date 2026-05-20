from lexer import Lexer, TokenType
from ast_nodes import NumberNode, BinOpNode, UnaryOpNode

class ParserError(Exception):
    pass

class Parser:
    def __init__(self, lexer: Lexer):
        self.lexer = lexer
        self.current_token = self.lexer.get_next_token()

    def error(self, custom_message=None):
        if custom_message:
            raise ParserError(f"Invalid syntax: {custom_message} at token {self.current_token}")
        raise ParserError(f"Invalid syntax at token {self.current_token}")

    def eat(self, token_type):
        if self.current_token.type == token_type:
            self.current_token = self.lexer.get_next_token()
        else:
            self.error(f"expected {token_type.name} but got {self.current_token.type.name}")

    def factor(self):
        """factor : (PLUS | MINUS) factor | NUMBER | LPAREN expr RPAREN"""
        token = self.current_token
        
        if token.type == TokenType.PLUS:
            self.eat(TokenType.PLUS)
            node = UnaryOpNode(token, self.factor())
            return node
            
        elif token.type == TokenType.MINUS:
            self.eat(TokenType.MINUS)
            node = UnaryOpNode(token, self.factor())
            return node
            
        elif token.type == TokenType.NUMBER:
            self.eat(TokenType.NUMBER)
            return NumberNode(token)
            
        elif token.type == TokenType.LPAREN:
            self.eat(TokenType.LPAREN)
            node = self.expr()
            self.eat(TokenType.RPAREN)
            return node
            
        else:
            self.error("unexpected factor")

    def exponent(self):
        """exponent : factor (POW factor)*"""
        # Right associativity for POW
        node = self.factor()
        
        if self.current_token.type == TokenType.POW:
            token = self.current_token
            self.eat(TokenType.POW)
            node = BinOpNode(left=node, op=token, right=self.exponent())
            
        return node

    def term(self):
        """term : exponent ((MUL | DIV) exponent)*"""
        node = self.exponent()
        
        while self.current_token.type in (TokenType.MUL, TokenType.DIV):
            token = self.current_token
            if token.type == TokenType.MUL:
                self.eat(TokenType.MUL)
            elif token.type == TokenType.DIV:
                self.eat(TokenType.DIV)
            node = BinOpNode(left=node, op=token, right=self.exponent())
            
        return node

    def expr(self):
        """expr : term ((PLUS | MINUS) term)*"""
        node = self.term()
        
        while self.current_token.type in (TokenType.PLUS, TokenType.MINUS):
            token = self.current_token
            if token.type == TokenType.PLUS:
                self.eat(TokenType.PLUS)
            elif token.type == TokenType.MINUS:
                self.eat(TokenType.MINUS)
            node = BinOpNode(left=node, op=token, right=self.term())
            
        return node

    def parse(self):
        if self.current_token.type == TokenType.EOF:
            return None
        node = self.expr()
        if self.current_token.type != TokenType.EOF:
            self.error("unexpected token after expression")
        return node
