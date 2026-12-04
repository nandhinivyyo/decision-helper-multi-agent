
from groq_client import run_agent


def pros_agent(decision):
    prompt = """
    Support Option A with exactly 3 arguments.
    Each argument must be ONE short sentence.
    Maximum 15 words per argument.
    No introduction, examples or conclusion.
    """
    return run_agent("PROS AGENT", prompt, decision)


def cons_agent(decision, pros):
    prompt = """
    Support Option B with exactly 3 arguments.
    Each argument must be ONE short sentence.
    Maximum 15 words per argument.
    No introduction, examples or conclusion.
    """
    return run_agent("CONS AGENT", prompt, f"Decision: {decision}\nPros: {pros}")


def pros_rebuttal(decision, pros, cons):
    prompt = """
    Defend Option A against Option B.
    Give exactly 2 counterarguments.
    Maximum 20 words each.
    No introduction or conclusion.
    """
    return run_agent("PROS REBUTTAL", prompt, f"Decision: {decision}\nPros: {pros}\nCons: {cons}")


def cons_rebuttal(decision, cons, pros_response):
    prompt = """
    Defend Option B against Option A.
    Give exactly 2 counterarguments.
    Maximum 20 words each.
    No introduction or conclusion.
    """
    return run_agent("CONS REBUTTAL", prompt, f"Decision: {decision}\nCons: {cons}\nPros Rebuttal: {pros_response}")



def judge_agent(decision, pros, cons, pros_response, cons_response):
    prompt = """
    Act as an impartial judge. Compare both options carefully.

    1. Understand the type of decision before recommending.
    2. Base your recommendation on the user's actual needs,
       goals and the arguments provided.
    3. Do not assume information the user has not provided.
    4. If important personal details are missing, give a
       general recommendation and mention the relevant uncertainty.
    5. Mention only uncertainties related to the current decision.
    6. Never mention career goals unless the decision is
       specifically related to career or education.
    7. Avoid unsupported claims and exaggerated statements.

    Use this exact format:

    RECOMMENDATION: Choose A or B with one sentence.
    REASONS: Give exactly 2 short reasons.
    TRADE-OFF: One short sentence.
    CONFIDENCE: Score out of 10.
    UNCERTAINTY: One relevant short sentence.

    Maximum 100 words total.
    Do not add an introduction or conclusion.
    """

    data = f"""
    Decision: {decision}
    Pros: {pros}
    Cons: {cons}
    Pros Rebuttal: {pros_response}
    Cons Rebuttal: {cons_response}
    """

    return run_agent("JUDGE AGENT", prompt, data)

def run_decision_helper(decision):
    pros = pros_agent(decision)
    if not pros:
        return

    cons = cons_agent(decision, pros)
    if not cons:
        return

    pros_response = pros_rebuttal(decision, pros, cons)
    if not pros_response:
        return

    cons_response = cons_rebuttal(decision, cons, pros_response)
    if not cons_response:
        return

    result = judge_agent(decision, pros, cons, pros_response, cons_response)

    if result:
        print("\n========== DECISION COMPLETED ==========")
        return result
