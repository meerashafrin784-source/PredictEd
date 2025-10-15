import streamlit as st

# Initialize navigation state
if "page" not in st.session_state:
    st.session_state.page = "home"

# Hidden Streamlit button to trigger navigation
if st.button("student_hidden", key="student_hidden"):
    st.session_state.page = "app"
    st.experimental_rerun()

# HTML/CSS button triggers the hidden button
st.markdown("""
            <style>
            .feature-card { background-color: #f9f9f9; border-radius: 15px; padding: 30px; width: 300px;
                        text-align: center; box-shadow: 0 4px 12px rgba(0,0,0,0.05); transition: transform 0.2s ease; }
            </style>
            <div class="feature-card">
                <a href="/app">
                    <h3>AI Predictions</h3>
                    <p>Forecast academic performance using smart algorithms.</p>
                </a>
            </div>

""", unsafe_allow_html=True)

# Conditional rendering
if st.session_state.page == "app":
    st.title("App Page")
    st.write("You are now in the App Page!")
