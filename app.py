import streamlit as st
from src.generate import find_best_match, generate_text, load_dataset_rows


st.set_page_config(
    page_title="AI Text Generator",
    layout="centered",
)

st.markdown(
    """
<style>
.big-title {
    font-size: 40px;
    font-weight: bold;
    text-align: center;
    color: #1f7a8c;
}
.sub-text {
    text-align: center;
    color: #5c6770;
}
.info-box {
    padding: 0.9rem 1rem;
    border-radius: 12px;
    background: #f3fbfd;
    border: 1px solid #cfeaf0;
    margin-bottom: 1rem;
}
</style>
""",
    unsafe_allow_html=True,
)

st.markdown('<div class="big-title">AI Text Generator</div>', unsafe_allow_html=True)


@st.cache_resource
def load_dataset():
    return load_dataset_rows()


dataset_rows = load_dataset()

st.sidebar.header("Dataset Info")
st.sidebar.write(f"Total Q&A pairs: {len(dataset_rows)}")
st.sidebar.caption("This app only looks up answers stored in the dataset file.")

prompt = st.text_area(
    "Enter your question:",
    height=100,
    placeholder="Example: What is the capital of France?",
)

if st.button("Generate"):
    if prompt.strip() == "":
        st.warning("Please enter a question.")
    else:
        with st.spinner("Searching dataset..."):
            matched_row = find_best_match(prompt)
            result = generate_text(prompt)

        if matched_row:
            st.subheader("Output")
            st.write(result)
            st.code(result, language="text")
        else:
            st.error(result)

st.markdown("---")
st.markdown("Built with Streamlit using dataset-only retrieval.")
