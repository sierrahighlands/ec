import unittest


class TestLogoMain(unittest.TestCase):

    def test_imports(self):
        try:
            pass
        except Exception:
            self.fail('Unable to import logo module')


if __name__ == '__main__':
    unittest.main()
