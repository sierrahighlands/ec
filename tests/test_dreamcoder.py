import unittest


class TestEcModule(unittest.TestCase):

    def test_imports(self):
        try:
            pass
        except Exception:
            self.fail('Unable to import ec module')


if __name__ == '__main__':
    unittest.main()
