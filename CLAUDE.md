# rag-eval-studio - AI Agent Guidelines

## Agent Context
If a user asks you to add new features to this studio:
1. All evaluation logic should be strictly typed and decoupled from the Streamlit UI (keep it in `evaluator.py`).
2. Streamlit state must be managed via `st.session_state` to prevent re-evaluating on every re-render.
