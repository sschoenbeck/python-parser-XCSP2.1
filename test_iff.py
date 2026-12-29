import unittest

from problem_parser import Predicate, make_functions


class IffTests(unittest.TestCase):
    def test_equivalence_of_comparisons(self):
        predicate = Predicate('P', 'int X int Y', 'iff(eq(X,1),eq(Y,1))')
        function = make_functions({'P': predicate})['P'].custom_function
        for x, y, expected in [(0, 0, True), (0, 1, False),
                               (1, 0, False), (1, 1, True)]:
            with self.subTest(x=x, y=y):
                self.assertIs(function.evaluate({'X': x, 'Y': y}), expected)

    def test_boolean_literals(self):
        for literal, expected in [('false', True), ('true', False)]:
            with self.subTest(literal=literal):
                predicate = Predicate('P', 'int X', f'iff(eq(X,1),{literal})')
                function = make_functions({'P': predicate})['P'].custom_function
                self.assertIs(function.evaluate({'X': 0}), expected)
