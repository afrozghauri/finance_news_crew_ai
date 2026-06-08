import streamlit as st
from crew import run_crew

st.set_page_config(
    page_title="Finance News Analysis Assistant",
    page_icon="📈",
    layout="wide",
)

st.title("📈 Finance & News Analysis Assistant")
st.markdown(
    "Powered by **CrewAI** · Multi-agent pipeline with fallback logic and Langfuse observability"
)

st.sidebar.header("About")
st.sidebar.info(
    "This app uses a 4-agent CrewAI pipeline to:\n"
    "1. **Research** latest financial news\n"
    "2. **Analyze** sentiment & risks\n"
    "3. **Write** a professional report\n"
    "4. **Review** and approve the output\n\n"
    "Fallback logic automatically switches to a backup LLM if the primary fails."
)

st.markdown("---")

topic = st.text_input(
    "Enter a company name, ticker, or financial topic:",
    placeholder="e.g. Apple Inc., TSLA, Federal Reserve interest rates",
)

if st.button("🔍 Analyze", type="primary"):
    if not topic.strip():
        st.warning("Please enter a topic before running the analysis.")
    else:
        with st.spinner("🤖 Agents are working... This may take 1–3 minutes."):
            try:
                result = run_crew(topic.strip())
                st.success("✅ Analysis complete!")
                st.markdown("---")
                st.markdown("## 📄 Generated Report")
                st.markdown(result)

                st.download_button(
                    label="⬇️ Download Report (.md)",
                    data=result,
                    file_name=f"report_{topic.replace(' ', '_')}.md",
                    mime="text/markdown",
                )
            except Exception as e:
                st.error(f"❌ An error occurred: {e}")
                st.info("Check your API keys in the `.env` file and try again.")