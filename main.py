
import os
from typing import TypedDict
from dotenv import load_dotenv
from groq import Groq
from langgraph.graph import StateGraph, START, END

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = "openai/gpt-oss-120b"


class DecisionState(TypedDict):
    decision: str
    pros: str
    cons: str
    pros_response: str
    cons_response: str
    result: str


def run_agent(name, prompt, data):
    print(f"\n========== {name} ==========")
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": prompt},
                {"role": "user", "content": data}
            ],
            temperature=0.4,
            max_completion_tokens=1000
        )
        output = response.choices[0].message.content
        print(output)
        return output
    except Exception as error:
        print("Groq API Error:", error)
        return None


def pros(state):
    result = run_agent("PROS AGENT",
        "Support Option A with exactly 3 short arguments, maximum 15 words each.",
        state["decision"])
    return {"pros": result or ""}


def cons(state):
    result = run_agent("CONS AGENT",
        "Support Option B with exactly 3 short arguments, maximum 15 words each.",
        f"{state['decision']}\nPros: {state['pros']}")
    return {"cons": result or ""}


def pros_rebuttal(state):
    result = run_agent("PROS REBUTTAL",
        "Defend Option A against Option B with exactly 2 counterarguments, maximum 20 words each.",
        f"{state['decision']}\nPros: {state['pros']}\nCons: {state['cons']}")
    return {"pros_response": result or ""}


def cons_rebuttal(state):
    result = run_agent("CONS REBUTTAL",
        "Defend Option B against Option A with exactly 2 counterarguments, maximum 20 words each.",
        f"{state['decision']}\nCons: {state['cons']}\nPros Rebuttal: {state['pros_response']}")
    return {"cons_response": result or ""}


def judge(state):
    prompt = """
    Act as an impartial judge. Compare both options.
    Use only the user's actual needs and provided arguments.
    Do not assume missing information.
    Give a general recommendation if details are missing.
    Mention only relevant uncertainties.
    Avoid unsupported claims.

    Use this exact format:
    RECOMMENDATION: Choose A or B with one sentence.
    REASONS: Exactly 2 short reasons.
    TRADE-OFF: One short sentence.
    CONFIDENCE: Score out of 10.
    UNCERTAINTY: One relevant short sentence.

    Maximum 100 words. No introduction or conclusion.
    """
    data = (
        f"Decision: {state['decision']}\n"
        f"Pros: {state['pros']}\n"
        f"Cons: {state['cons']}\n"
        f"Pros Rebuttal: {state['pros_response']}\n"
        f"Cons Rebuttal: {state['cons_response']}"
    )
    result = run_agent("JUDGE AGENT", prompt, data)
    return {"result": result or ""}


# LangGraph workflow
graph = StateGraph(DecisionState)

graph.add_node("pros", pros)
graph.add_node("cons", cons)
graph.add_node("pros_rebuttal", pros_rebuttal)
graph.add_node("cons_rebuttal", cons_rebuttal)
graph.add_node("judge", judge)

graph.add_edge(START, "pros")
graph.add_edge("pros", "cons")
graph.add_edge("cons", "pros_rebuttal")
graph.add_edge("pros_rebuttal", "cons_rebuttal")
graph.add_edge("cons_rebuttal", "judge")
graph.add_edge("judge", END)

app = graph.compile()


def main():
    print("\n======= DECISION HELPER AI =======")
    decision = input("\nWhat decision are you struggling with?\n> ").strip()

    if not decision:
        print("Please enter a valid decision.")
        return

    state = {
        "decision": decision,
        "pros": "",
        "cons": "",
        "pros_response": "",
        "cons_response": "",
        "result": ""
    }

    try:
        result = app.invoke(state)
        if not result["result"]:
            print("\nDecision analysis could not be completed.")
        else:
            print("\n========== DECISION COMPLETED ==========")
    except Exception as error:
        print("Application Error:", error)


if __name__ == "__main__":
    main()
