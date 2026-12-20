import unittest, sys, pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parent.parent))
from core import Interview, score_answer, QUESTIONS
class T(unittest.TestCase):
 def test_roles(self): self.assertEqual(len(QUESTIONS),3)
 def test_strong_beats_weak(self):
  strong=score_answer("I built machine learning projects in Python, for example a model evaluated with precision and recall, and the result improved.",["python","machine learning","project","model"])
  weak=score_answer("I like AI.",["python","machine learning","project","model"])
  self.assertGreater(strong["score"],weak["score"])
 def test_flow(self):
  iv=Interview(name="Thomas"); r=iv.answer("Python machine learning project model data evaluation result example "*4)
  self.assertFalse(r["finished"]); self.assertEqual(iv.summary()["answered"],1)
 def test_bad_role(self):
  with self.assertRaises(ValueError): Interview("Chef")
if __name__=="__main__": unittest.main()
