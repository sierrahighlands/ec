import unittest


class TestTowerMain(unittest.TestCase):

    def test_imports(self):
        try:
            pass
        except Exception:
            self.fail('Unable to import tower module')


if __name__ == '__main__':
    unittest.main()
