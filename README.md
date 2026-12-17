# Intelligent Multilingual Student Feedback Analysis and Academic Improvement System

A Python and Streamlit micro-project for analyzing anonymous student comments in English, Hindi, Marathi and selected code-mixed phrases.

## Run locally

Use Python 3.12. Open a terminal in the extracted project folder and run

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

The dashboard starts with ten illustrative comments. Replace them with one comment per line and press Ctrl+Enter to update the results. Use anonymous examples only.

## Quick demonstration

Try `Teaching accha hai but syllabus lengthy hai`. Teaching Quality is positive and Syllabus is negative. Open the Syllabus recommendation to see a suggested action and a supporting comment.

| Example | Aspect | Output |
| --- | --- | --- |
| The professor explains concepts clearly. | Teaching Quality | Positive |
| The syllabus is too lengthy to complete on time. | Syllabus | Negative |
| Assignments are useful, but deadlines are very short. | Assignments | Mixed |
| Examination questions are moderately difficult. | Examinations | Neutral |

## How it works

1. Normalize Unicode, lowercase text and map selected emojis to sentiment words.
2. Split comments into clauses and match keywords for teaching, syllabus, assignments, exams and labs.
3. Combine positive and negative cues per aspect within each comment. Both cues give Mixed. Missing cues give Neutral. Unrecognized topics go to Review.
4. Rank aspects by twice the number of negative comments plus the number of mixed comments. A negative and a mixed comment about the same aspect give 3 points. Ties follow the category order in analysis.py.
5. Show a predefined action and the first relevant example for each flagged aspect.

## Testing and limits

Run `python -m unittest -v` for the slide examples, language checks, emoji handling and ranking. The analysis tests use only the Python standard library.

This is a rule-based baseline. It can miss spelling variations, sarcasm, negation and separate opinions in a single clause. The score measures complaint volume and has no validated threshold. The examples are illustrative, with no measured real-world accuracy. Training XLM-RoBERTa and evaluating it on labeled multilingual feedback are future work.
