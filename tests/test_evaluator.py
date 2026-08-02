import pytest
from unittest.mock import patch, MagicMock
from rag_eval.evaluator import evaluate_rag
import json

@patch("rag_eval.evaluator.litellm.completion")
def test_evaluate_rag(mock_completion):
    mock_resp = MagicMock()
    mock_resp.choices = [MagicMock()]
    mock_resp.choices[0].message.content = json.dumps({
        "context_relevance": {"score": 5, "reason": "Good"},
        "groundedness": {"score": 4, "reason": "Okay"},
        "answer_relevance": {"score": 5, "reason": "Perfect"},
        "overall_score": 4.6
    })
    mock_completion.return_value = mock_resp
    
    result = evaluate_rag("Q", "C", "A")
    assert "overall_score" in result
    assert result["overall_score"] == 4.6
    assert result["groundedness"]["score"] == 4
