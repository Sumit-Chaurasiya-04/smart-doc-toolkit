import streamlit as st
import pandas as pd
from logic import merge_pdfs, split_pdf, extract_metadata
from ai_engine import LocalSearchEngine

# Page Config
st.set_page_config(page_title="Smart Doc Toolkit", page_icon="📂", layout="wide")

st.title("📂 Smart Document Toolkit")
st.markdown("### Secure, Local, AI-Powered PDF Management")

# Sidebar
st.sidebar.header("Navigation")
mode = st.sidebar.radio("Choose Mode", ["Utility Tools", "AI Search & Analytics"])

if mode == "Utility Tools":
    st.header("🛠️ PDF Utilities")
    
    tab1, tab2 = st.tabs(["Merge PDFs", "Split PDF"])
    
    with tab1:
        st.subheader("Merge Files")
        files = st.file_uploader("Upload PDFs", type="pdf", accept_multiple_files=True)
        if files and st.button("Merge Now"):
            try:
                merged_pdf = merge_pdfs(files)
                st.success("Merged successfully!")
                st.download_button("Download Merged PDF", merged_pdf, "merged_doc.pdf", "application/pdf")
            except Exception as e:
                st.error(f"Error: {e}")

    with tab2:
        st.subheader("Split File")
        file = st.file_uploader("Upload Single PDF", type="pdf", key="split")
        page_range = st.text_input("Page Range (e.g., 1-3 or 1,5)", "1")
        if file and st.button("Split Now"):
            try:
                split_pdf_data = split_pdf(file, page_range)
                st.success("Split successfully!")
                st.download_button("Download Split PDF", split_pdf_data, "split_doc.pdf", "application/pdf")
            except Exception as e:
                st.error(f"Error: {e}")

elif mode == "AI Search & Analytics":
    st.header("🤖 Local AI & Analytics")
    
    # Initialize Session State for AI
    if 'engine' not in st.session_state:
        st.session_state.engine = LocalSearchEngine()
    
    upload_ai = st.file_uploader("Upload PDFs for Analysis", type="pdf", accept_multiple_files=True, key="ai_upload")
    
    if upload_ai:
        if st.button("Ingest & Analyze Documents"):
            with st.spinner("AI is reading your documents... (runs locally on CPU)"):
                count = st.session_state.engine.ingest_documents(upload_ai)
                st.success(f"Indexed {count} documents.")
                
                # Create DataFrame for Metadata
                meta_list = [extract_metadata(f) for f in upload_ai]
                st.session_state.df = pd.DataFrame(meta_list)

    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("🔍 AI Q&A")
        query = st.text_input("Ask a specific question (e.g., 'What is the roadmap?'):")
        
        if query and 'engine' in st.session_state:
            if not st.session_state.engine.documents:
                 st.warning("⚠️ No documents indexed. Click 'Ingest' first.")
            else:
                with st.spinner("AI is thinking..."):
                    results = st.session_state.engine.search(query)
                
                if not results:
                    st.warning("I couldn't find a specific answer in the text.")
                
                for res in results:
                    st.success(f"**Answer found in {res['filename']}:**")
                    st.markdown(f"### 💡 {res['answer']}")
                    with st.expander("See Context"):
                        st.write(res['preview'])

    with col2:
        st.subheader("📊 Data Export")
        if 'df' in st.session_state:
            st.dataframe(st.session_state.df)
            csv = st.session_state.df.to_csv(index=False).encode('utf-8')
            st.download_button("Download Excel/CSV", csv, "doc_audit.csv", "text/csv")
            st.caption("Use this CSV for the Power BI Template.")
        else:
            st.write("Upload and ingest files to see analytics.")