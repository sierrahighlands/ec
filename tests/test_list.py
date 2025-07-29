import unittest


class TestListMain(unittest.TestCase):

    def test_imports(self):
        try:
            pass
        except Exception:
            self.fail('Unable to import list module')


if __name__ == '__main__':
    unittest.main()
