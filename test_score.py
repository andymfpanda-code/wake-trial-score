import unittest
from score import score
def row(i="one",e=True,s="decoded",p=True):
    return dict(id=i,expected=e,status=s,predicted=p)

class Tests(unittest.TestCase):
    def test_counts(self):
        rows=[row(),row("two",False),row("three",False,"timeout",None),row("four",True,"error",None)]
        self.assertEqual(score(rows),dict(total=4,decoded=2,timeouts=1,errors=1,positive=2,hits=1,negative=2,false_activations=1))
    def test_duplicate(self):
        with self.assertRaises(ValueError): score([row(),row()])
    def test_timeout_not_false(self):
        with self.assertRaises(ValueError): score([row(s="timeout",p=False)])
    def test_no_truthy_integer(self):
        with self.assertRaises(ValueError): score([row(e=1)])
    def test_no_missing_prediction(self):
        with self.assertRaises(ValueError): score([row(p=None)])
    def test_reject_empty(self):
        with self.assertRaises(ValueError): score([])
    def test_no_false_triggers(self):
        self.assertEqual(score([row(e=False,p=False)])["false_activations"],0)
