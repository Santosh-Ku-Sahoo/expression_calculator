import unittest
from lexer import Lexer, LexerError
from parser_module import Parser, ParserError
from evaluator import Evaluator, EvaluatorError

class TestCalculator(unittest.TestCase):
    def evaluate_expression(self, text):
        lexer = Lexer(text)
        parser = Parser(lexer)
        tree = parser.parse()
        evaluator = Evaluator()
        return evaluator.evaluate(tree)

    def test_basic_arithmetic(self):
        self.assertEqual(self.evaluate_expression("2 + 3"), 5)
        self.assertEqual(self.evaluate_expression("10 - 4"), 6)
        self.assertEqual(self.evaluate_expression("5 * 6"), 30)
        self.assertEqual(self.evaluate_expression("20 / 4"), 5)

    def test_operator_precedence(self):
        self.assertEqual(self.evaluate_expression("2 + 3 * 4"), 14)
        self.assertEqual(self.evaluate_expression("(2 + 3) * 4"), 20)
        self.assertEqual(self.evaluate_expression("10 - 2 * 3"), 4)

    def test_unary_operations(self):
        self.assertEqual(self.evaluate_expression("-5 + 3"), -2)
        self.assertEqual(self.evaluate_expression("-(3 + 2)"), -5)
        self.assertEqual(self.evaluate_expression("+5"), 5)
        self.assertEqual(self.evaluate_expression("5 * -2"), -10)
        self.assertEqual(self.evaluate_expression("5 * +2"), 10)

    def test_exponentiation(self):
        self.assertEqual(self.evaluate_expression("2 ^ 3"), 8)
        self.assertEqual(self.evaluate_expression("2 ^ 3 ^ 2"), 512)
        self.assertEqual(self.evaluate_expression("(2 ^ 3) ^ 2"), 64)
        self.assertEqual(self.evaluate_expression("2 * 3 ^ 2"), 18)

    def test_floats(self):
        self.assertEqual(self.evaluate_expression("2.5 + 3.5"), 6.0)
        self.assertEqual(self.evaluate_expression("10 / 3"), 10/3)
        self.assertEqual(self.evaluate_expression("0.5 * 4"), 2.0)

    def test_errors(self):
        with self.assertRaises(LexerError):
            self.evaluate_expression("2 & 3")
        with self.assertRaises(ParserError):
            self.evaluate_expression("2 + * 3")
        with self.assertRaises(ParserError):
            self.evaluate_expression("2 + 3 )")
        with self.assertRaises(EvaluatorError):
            self.evaluate_expression("10 / 0")
        with self.assertRaises(LexerError):
            self.evaluate_expression("1.2.3 + 4")
        with self.assertRaises(ParserError):
            self.evaluate_expression("(2 + 3")

if __name__ == '__main__':
    unittest.main()
