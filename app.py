from pathlib import Path
import streamlit as st
from analysis import analyze, rank

st.set_page_config(page_title="Feedback Lab", layout="wide")
st.caption("SNLP  /  ACADEMIC QUALITY")
st.title("Student feedback analysis")
st.write("Enter one anonymous comment per line. Try English, Hindi, Marathi or a mix.")
sample = Path(__file__).with_name("sample.txt").read_text(encoding="utf-8")
raw = st.text_area("Student comments", sample, height=195)
comments = [line.strip() for line in raw.splitlines() if line.strip()]
rows = []
for comment in comments:
    for aspect, label in (analyze(comment) or {"Unclassified": "Review"}).items():
        rows.append(dict(Aspect=aspect, Sentiment=label, Comment=comment))
issues = rank(rows)
a, b, c = st.columns(3)
a.metric("Comments", len(comments))
b.metric("Aspects with concerns", len(issues))
c.metric("Unclassified comments", sum(r["Sentiment"] == "Review" for r in rows))
st.subheader("Improvement priorities")
st.caption("Each negative mention adds 2 points. Mixed mentions add 1. Higher totals appear first.")
if issues:
    for i, issue in enumerate(issues, 1):
        with st.expander(f"{i}. {issue['Aspect']} · {issue['Score']} points", expanded=i == 1):
            st.write(issue["Action"])
            st.caption(f"{issue['Concerns']} of {issue['Mentions']} mentions raised concerns. Example below.")
            st.text(issue["Evidence"])
else:
    st.info("No negative or mixed opinions detected.")
st.subheader("Comment breakdown")
if rows:
    st.dataframe(rows, hide_index=True)
st.caption("Keyword-based prototype. Neutral means no sentiment cue matched. Review results before taking action.")
