import json

import litellm

EVAL_PROMPT = """You are an impartial judge evaluating a RAG (Retrieval-Augmented Generation) response.
You will be given the User's Question, the Retrieved Context, and the AI's Answer.
Please evaluate the answer on three metrics (1-5 scale, 5 being best):
1. context_relevance: Does the context actually contain the answer to the question?
2. groundedness: Is the answer entirely based on the provided context without hallucinating?
3. answer_relevance: Does the answer directly address the user's question?

Output JSON format:
{
    "context_relevance": {"score": int, "reason": "str"},
    "groundedness": {"score": int, "reason": "str"},
    "answer_relevance": {"score": int, "reason": "str"},
    "overall_score": float
}
"""

def evaluate_rag(question: str, context: str, answer: str, model: str = "gpt-4o-mini") -> dict:
    prompt = f"Question: {question}\n\nContext:\n{context}\n\nAnswer:\n{answer}"
    
    response = litellm.completion(
        model=model,
        messages=[
            {"role": "system", "content": EVAL_PROMPT},
            {"role": "user", "content": prompt}
        ],
        response_format={"type": "json_object"}
    )
    
    try:
        return json.loads(response.choices[0].message.content)
    except Exception as e:  # noqa: BLE001
        return {"error": f"Failed to parse eval: {e}"}
