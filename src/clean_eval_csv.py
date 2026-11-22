import re
import pandas as pd

df = pd.read_csv("report/llm_evaluation_results.csv")

def clean_think(text):
    if not isinstance(text, str):
        return text
    return re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL).strip()

df["LLM_Response"] = df["LLM_Response"].apply(clean_think)
df.to_csv("report/llm_evaluation_results.csv", index=False)
print("Cleaned evaluation results saved successfully!")
for idx, r in df.iterrows():
    print(f"[{r['Question_ID']}] Q: {r['Question']}")
    print(f"  A: {r['LLM_Response']}")
