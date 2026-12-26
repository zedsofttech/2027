import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from ats_checker import check, extract_keywords


class TestAtsChecker(unittest.TestCase):
    def test_extracts_keywords_and_phrases(self):
        jd = "We need Python and machine learning. Python, Docker, REST API."
        keywords = extract_keywords(jd)
        self.assertIn("python", keywords)
        self.assertIn("machine learning", keywords)
        self.assertIn("docker", keywords)

    def test_score_and_missing(self):
        resume = "Python developer. Built REST API services with Docker."
        jd = "Python, Docker, Kubernetes, REST API, machine learning."
        result = check(resume, jd)
        self.assertIn("python", result["matched"])
        self.assertIn("kubernetes", result["missing"])
        self.assertGreater(result["score"], 0)
        self.assertLess(result["score"], 100)

    def test_stopwords_excluded(self):
        keywords = extract_keywords("The candidate will work with the team.")
        self.assertNotIn("the", keywords)
        self.assertNotIn("team", keywords)


if __name__ == "__main__":
    unittest.main()
