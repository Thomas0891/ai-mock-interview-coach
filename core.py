"""AI Mock Interview Coach — role questions, scoring, follow-ups.

Scoring is transparent and rule-based (relevance, structure, depth,
specificity) so feedback is explainable offline. An LLM can be layered
on later; the coach never needs an API key to work.
"""
from __future__ import annotations
import re

QUESTIONS = {
 "AI/ML Engineer": [
   ("Tell me about yourself and your AI/ML background.", ["python","machine learning","project","model"]),
   ("Explain a machine learning project you built end to end.", ["data","model","evaluation","result","deployed"]),
   ("How do you evaluate a classification model?", ["precision","recall","f1","confusion matrix","validation"]),
   ("What is overfitting and how do you prevent it?", ["overfitting","regularization","cross validation","training","test"]),
   ("Explain how a CNN works for image classification.", ["convolution","feature","pooling","tensorflow","image"]),
   ("What are LLMs and how have you used them?", ["llm","prompt","langchain","generative","agent"]),
 ],
 "Data Scientist": [
   ("Tell me about yourself and your data science background.", ["python","data","analysis","project"]),
   ("Walk me through your data cleaning process.", ["missing","outlier","cleaning","pandas","duplicate"]),
   ("How do you choose between models?", ["accuracy","validation","metric","baseline","compare"]),
   ("Explain bias and variance.", ["bias","variance","overfitting","underfitting"]),
   ("How do you communicate findings to non-technical people?", ["visualization","dashboard","stakeholder","story","insight"]),
   ("Describe an EDA you performed.", ["eda","distribution","correlation","visualization","insight"]),
 ],
 "Data Analyst": [
   ("Tell me about yourself and your analytics background.", ["sql","python","data","dashboard"]),
   ("How do you write a SQL query to find top customers?", ["select","group by","order by","join","sum"]),
   ("How do you handle missing data?", ["missing","impute","drop","mean","median"]),
   ("Which charts do you use and when?", ["bar","line","scatter","trend","comparison"]),
   ("How do you check data quality?", ["duplicate","null","outlier","validation","accuracy"]),
   ("Describe a dashboard or report you built.", ["dashboard","kpi","insight","visualization","stakeholder"]),
 ],
}
STRUCTURE = ["first","then","because","for example","result","finally","however","so "]

def score_answer(answer, keywords):
    text = (answer or "").lower(); words = re.findall(r"[a-z0-9']+", text)
    if len(words) < 5:
        return {"score": 1.0, "relevance": 0, "structure": 0, "depth": 0,
                "feedback": "Answer is too short — aim for 60-120 words with an example.",
                "matched": [], "missing": keywords}
    matched = [k for k in keywords if k in text]
    relevance = len(matched)/len(keywords) if keywords else 0
    structure = min(1.0, sum(1 for s in STRUCTURE if s in text)/3)
    depth = min(1.0, len(words)/90)
    specificity = 1.0 if re.search(r"\d|%|project|built|used|improved", text) else 0.4
    score = round(10*(0.45*relevance + 0.2*structure + 0.2*depth + 0.15*specificity), 1)
    tips = []
    if relevance < 0.6: tips.append("Cover: " + ", ".join(k for k in keywords if k not in matched))
    if structure < 0.6: tips.append("Use structure: situation -> action -> result.")
    if depth < 0.6: tips.append("Add more detail and a concrete example.")
    if not tips: tips.append("Strong answer — keep this structure.")
    return {"score": score, "relevance": round(relevance,2), "structure": round(structure,2),
            "depth": round(depth,2), "matched": matched,
            "missing": [k for k in keywords if k not in matched],
            "feedback": " ".join(tips)}

class Interview:
    def __init__(self, role="AI/ML Engineer", name="Candidate"):
        if role not in QUESTIONS: raise ValueError(f"unknown role: {role}")
        self.role, self.name, self.index, self.results = role, name, 0, []
    def greeting(self):
        return f"Hello {self.name}, welcome to your {self.role} mock interview. I will ask {len(QUESTIONS[self.role])} questions."
    def current_question(self):
        qs = QUESTIONS[self.role]
        return qs[self.index][0] if self.index < len(qs) else None
    def answer(self, text):
        qs = QUESTIONS[self.role]
        if self.index >= len(qs): raise ValueError("interview finished")
        question, keywords = qs[self.index]
        result = score_answer(text, keywords)
        follow_up = None
        if result["score"] < 5:
            follow_up = "Can you give a specific example from your own project to support that?"
        self.results.append({"question": question, "answer": text, **result})
        self.index += 1
        return {**result, "follow_up": follow_up, "next_question": self.current_question(),
                "finished": self.index >= len(qs)}
    def summary(self):
        if not self.results: return {"average": 0, "verdict": "Not started", "answered": 0}
        avg = round(sum(r["score"] for r in self.results)/len(self.results), 1)
        verdict = "Selected (mock)" if avg >= 7 else "Borderline — practise weak areas" if avg >= 5 else "Not selected yet — keep practising"
        return {"average": avg, "verdict": verdict, "answered": len(self.results),
                "weakest": min(self.results, key=lambda r: r["score"])["question"]}

if __name__ == "__main__":
    iv = Interview(name="Thomas"); print(iv.greeting())
    print(iv.answer("I am a final year B.Tech CSE student. I built machine learning projects in Python, "
                    "for example a face recognition model, and evaluated results with precision and recall."))
