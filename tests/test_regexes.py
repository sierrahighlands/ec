import unittest


class TestRegexesMain(unittest.TestCase):

    def test_imports(self):
        try:
            pass
        except Exception:
            self.fail('Unable to import regexes module')


if __name__ == '__main__':
    unittest.main()
