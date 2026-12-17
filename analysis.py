"""Small, transparent aspect-based sentiment baseline."""
import re
import unicodedata

ASPECTS = {
    "Teaching Quality": "professor|teacher|teachers|teaching|lectures?|faculty|शिक्षक|प्राध्यापक|पढ़ाई|शिकवणे",
    "Syllabus": "syllabus|curriculum|पाठ्यक्रम|अभ्यासक्रम",
    "Assignments": "assignments?|homework|deadlines?|गृहपाठ|गृहकार्य|असाइनमेंट",
    "Examinations": "exams?|examinations?|tests?|papers?|परीक्षा|पेपर",
    "Laboratories": "labs?|laboratory|computers?|प्रयोगशाळा|प्रयोगशाला",
}
ACTIONS = {
    "Teaching Quality": "Add a worked example and reserve time for questions in each lecture.",
    "Syllabus": "Review topic coverage against available teaching hours.",
    "Assignments": "Coordinate due dates across courses and review the submission window.",
    "Examinations": "Review question difficulty and timing with the exam committee.",
    "Laboratories": "Check equipment availability and schedule a maintenance session.",
}
POS = "good|great|excellent|helpful|useful|clearly|clear|easy|अच्छा|अच्छी|अच्छे|चांगला|चांगले|चांगली|छान|उपयोगी|सोपी|acha|accha|mast"
NEG = "bad|poor|confusing|unclear|lengthy|too long|very short|too short|too difficult|too hard|broken|खराब|कठीण|मोठा|कठिन|लंबा|मुश्किल|बेकार|kharab|mushkil|hard hai"


def matches(pattern, text):
    return re.search(r"(?<!\w)(?:" + pattern + r")(?!\w)", text)


def analyze(comment):
    text = unicodedata.normalize("NFC", comment).lower()
    for emoji in ("👍", "😊", "👎", "😞"):
        text = text.replace(emoji, " good " if emoji in "👍😊" else " bad ")
    opinions = {}
    current = []
    for clause in re.split(r"[,.!?;।]|\b(?:but|however|lekin|पण|लेकिन|परंतु)\b", text):
        current = [a for a, pattern in ASPECTS.items() if matches(pattern, clause)] or current
        clause = re.sub(r"\bnot (?:good|clear|useful|helpful)\b|अच्छा नहीं|चांगले नाही", "bad", clause)
        clause = re.sub(r"\bnot bad\b", "good", clause)
        for aspect in current:
            signs = opinions.setdefault(aspect, set())
            if matches(POS, clause):
                signs.add("Positive")
            if matches(NEG, clause):
                signs.add("Negative")
    return {a: "Mixed" if len(s) == 2 else next(iter(s), "Neutral")
            for a, s in opinions.items()}


def rank(rows):
    issues = []
    for aspect, action in ACTIONS.items():
        mentions = [r for r in rows if r["Aspect"] == aspect]
        concerns = [r for r in mentions if r["Sentiment"] in ("Negative", "Mixed")]
        if concerns:
            score = sum(2 if r["Sentiment"] == "Negative" else 1 for r in concerns)
            issues.append(dict(Aspect=aspect, Score=score, Concerns=len(concerns),
                               Mentions=len(mentions), Action=action, Evidence=concerns[0]["Comment"]))
    return sorted(issues, key=lambda item: -item["Score"])
