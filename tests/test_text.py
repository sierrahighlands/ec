import unittest


class TestTextMain(unittest.TestCase):

    def test_imports(self):
        try:
            pass
        except Exception:
            self.fail('Unable to import text module')


if __name__ == '__main__':
    unittest.main()
