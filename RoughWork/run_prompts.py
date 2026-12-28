MY_QUESTION = "What is RAG in one sentence?"     # <- a question about YOUR corpus
PROMPTS = {
    "A · concise": "You are concise.",
    "B · new-starter guide": "You are explaining to a new employee on their first day. Use plain words and one example.",
    "C · poet": "You are a poet. Answer in four short rhyming lines.",
    "D · impatient expert": "You are a brilliant but impatient expert. Be accurate and skip all pleasantries.",
}

def ask(question: str, model: str = "gpt-4o-mini", temperature: float = 0.7) -> str:
    """Single LLM Call. Returns the assistant's reply"""
    response = client.chat.completions.create(
        model = model, 
        temperature = temperature,
        messages = [
            {"role": "system", "content": "You are a yoga instructor"},
            {"role": "user", "content": question},
        ],
    )
    return response.choices[0].message.content

if True:
    out = [f"# Week 1 practice\n\n**Question (the same in every run):** {MY_QUESTION}\n"]
    for name, system in PROMPTS.items():
        answer = ask(MY_QUESTION, system=system)
        out.append(f"## Prompt {name}\n\n**System prompt:** {system}\n\n{answer}\n")
        print(f"--- {name}\n{answer}\n")
    out.append("## What changed?\n\n<2–3 sentences: what stayed the same, what changed most, when you'd change the system prompt rather than anything else>\n")
    notes = Path("../docs/runs/week1-practice.md")
    if notes.exists():                    # never overwrite your written answers
        print("already there, not overwritten:", notes)
    else:
        notes.write_text("\n".join(out), encoding="utf-8")
        print("wrote", notes)