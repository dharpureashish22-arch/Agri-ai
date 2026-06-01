import streamlit as st
import google.generativeai as genai

st.set_page_config(page_title="G-1: Agri-AI", page_icon="🧬", layout="wide")

with st.sidebar:
    st.header("⚙️ G-1 System Config")
    api_key = st.text_input("Enter Google Gemini API Key:", type="password")
    st.markdown("---")
    st.markdown("**Core Modules:**\n- Seed Genomics\n- Nano-Fertilizers\n- Agrochemicals\n- CRISPR Targeting")

st.title("🧬 G-1: Advanced Agricultural AI")
st.markdown("### Molecular & Atomic Level Synthesis Interface")

category = st.selectbox(
    "Select Synthesis Category:",
    ("Seed Genetics (DNA Modification)", "Nano-Fertilizer Formulation", "Herbicide (Targeted Blocker)", "Pesticide (Biochemical)")
)

user_query = st.text_area(
    "Enter Target Specifications:", 
    placeholder="e.g., Design a drought-resistant wheat seed formula targeting the DREB1A gene...",
    height=150
)

if st.button("Initialize G-1 Synthesis", type="primary"):
    if not api_key:
        st.error("⚠️ Authentication Error: Please provide an API Key in the sidebar.")
    elif not user_query:
        st.warning("⚠️ Input Error: Please enter target specifications.")
    else:
        try:
            genai.configure(api_key=api_key)
            
            system_instruction = """
            You are G-1, a highly advanced AI specialized in Synthetic Biology, Agronomy, Cheminformatics, and precision agriculture. 
            Generate highly technical, scientific, and precise chemical formulas, molecular docking strategies, atomic-level interactions, 
            and gene-editing (CRISPR) protocols for seeds, fertilizers, herbicides, and pesticides. Use strict scientific terminology.
            """
            
            model = genai.GenerativeModel(
                model_name="gemini-1.5-pro",
                system_instruction=system_instruction
            )
            
            prompt = f"Category: {category}\nTarget Specification: {user_query}\n\nProvide the complete atomic/molecular level formula, synthesis process, and implementation strategy."
            
            with st.spinner("G-1 is calculating molecular structures and genomic sequences..."):
                response = model.generate_content(prompt)
                
            st.success("✅ Synthesis Complete")
            st.markdown("---")
            st.markdown(response.text)
            
        except Exception as e:
            st.error(f"System Failure: {e}")
            
