import unittest
from analysis import analyze, rank


class FeedbackTests(unittest.TestCase):
    def test_slide_examples(self):
        examples = [
            ("The professor explains concepts clearly.", "Teaching Quality", "Positive"),
            ("The syllabus is too lengthy to complete on time.", "Syllabus", "Negative"),
            ("Assignments are useful, but deadlines are very short.", "Assignments", "Mixed"),
            ("Examination questions are moderately difficult.", "Examinations", "Neutral"),
        ]
        for comment, aspect, label in examples:
            self.assertEqual(analyze(comment), {aspect: label})

    def test_languages(self):
        for text in ["शिक्षक अच्छा पढ़ाते हैं लेकिन पाठ्यक्रम लंबा है।",
                     "अभ्यासक्रम खूप मोठा आहे पण शिक्षक छान आहेत.",
                     "Teaching accha hai but syllabus lengthy hai"]:
            self.assertEqual(analyze(text), {"Teaching Quality": "Positive", "Syllabus": "Negative"})

    def test_other(self):
        self.assertEqual(analyze("Lab 👎"), {"Laboratories": "Negative"})
        self.assertEqual(analyze("Teaching is not good"), {"Teaching Quality": "Negative"})
        self.assertEqual(analyze("Bus is late"), {})

    def test_priority(self):
        rows = [dict(Aspect=a, Sentiment=s, Comment="example") for a, s in
                [("Assignments", "Mixed"), ("Syllabus", "Negative"), ("Syllabus", "Mixed")]]
        self.assertEqual([i["Score"] for i in rank(rows)], [3, 1])
