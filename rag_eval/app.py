import pandas as pd
import streamlit as st

from rag_eval.evaluator import evaluate_rag

st.set_page_config(page_title="RAG Eval Studio", page_icon="📊", layout="wide")

st.title("📊 RAG Eval Studio")
st.markdown("Evaluate Retrieval-Augmented Generation responses using LLM-as-a-judge.")

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Input")
    model = st.selectbox("Evaluator Model", ["gpt-4o-mini", "claude-3-haiku-20240307", "ollama/llama3"])
    
    question = st.text_area("User Question", "What is the capital of France?")
    context = st.text_area("Retrieved Context", "France is a country in Western Europe. Paris is its capital and largest city.")
    answer = st.text_area("RAG Answer", "The capital of France is Paris.")
    
    if st.button("Evaluate RAG Pipeline", type="primary"):
        with st.spinner("Evaluating..."):
            results = evaluate_rag(question, context, answer, model=model)
            st.session_state['last_eval'] = results

with col2:
    st.subheader("Evaluation Results")
    
    if 'last_eval' in st.session_state:
        res = st.session_state['last_eval']
        if "error" in res:
            st.error(res["error"])
        else:
            st.metric("Overall Score", f"{res.get('overall_score', 0)}/5.0")
            
            metrics = [
                {"Metric": "Context Relevance", "Score": res['context_relevance']['score'], "Reasoning": res['context_relevance']['reason']},
                {"Metric": "Groundedness", "Score": res['groundedness']['score'], "Reasoning": res['groundedness']['reason']},
                {"Metric": "Answer Relevance", "Score": res['answer_relevance']['score'], "Reasoning": res['answer_relevance']['reason']},
            ]
            
            df = pd.DataFrame(metrics)
            st.dataframe(df, use_container_width=True)
    else:
        st.info("Click 'Evaluate' to see results here.")
