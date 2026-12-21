import unittest
import app


class Tests(unittest.TestCase):
    def test_examples(self):
        self.assertTrue(app.blockers(dict(tests=True,review=True,rollback=True)) == [])
        self.assertTrue(app.blockers(dict(tests=True,review=True,rollback=True),True) == ["restore"])
        self.assertTrue(len(app.blockers({})) == 3)
