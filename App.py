import streamlit as st
import pickle

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Fake News Detector",
    page_icon="📰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #f5f7fb;
}

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #111827;
}

section[data-testid="stSidebar"] * {
    color: white !important;
}

/* Main title */
.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: 800;
    color: #111827;
    margin-top: 10px;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    font-size: 18px;
    color: #64748b;
    margin-bottom: 35px;
}

/* Section titles */
.section-title {
    font-size: 28px;
    font-weight: 750;
    color: #111827;
    margin-top: 20px;
    margin-bottom: 8px;
}

.section-description {
    color: #64748b;
    font-size: 16px;
    margin-bottom: 15px;
}

/* Information cards */
.info-card {
    background-color: white;
    border: 1px solid #e2e8f0;
    border-radius: 15px;
    padding: 20px;
    margin-bottom: 15px;
    box-shadow: 0px 3px 12px rgba(0,0,0,0.05);
}

.info-title {
    font-size: 20px;
    font-weight: 700;
    color: #111827;
    margin-bottom: 8px;
}

.info-text {
    font-size: 15px;
    color: #475569;
    line-height: 1.6;
}

/* Result cards */
.result-real {
    background-color: #ecfdf5;
    border: 2px solid #10b981;
    border-radius: 18px;
    padding: 30px;
    text-align: center;
    margin-top: 25px;
}

.result-fake {
    background-color: #fff1f2;
    border: 2px solid #ef4444;
    border-radius: 18px;
    padding: 30px;
    text-align: center;
    margin-top: 25px;
}

.result-title {
    font-size: 30px;
    font-weight: 800;
    color: #111827;
    margin-bottom: 10px;
}

.result-description {
    font-size: 17px;
    color: #374151;
}

/* Buttons */
.stButton > button {
    width: 100%;
    border-radius: 10px;
    border: none;
    padding: 12px;
    font-size: 16px;
    font-weight: 650;
}

/* Text area */
textarea {
    border-radius: 14px !important;
}

/* Divider */
hr {
    margin-top: 30px;
    margin-bottom: 30px;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# LOAD MODEL AND VECTORIZER
# --------------------------------------------------

try:

    with open("fake_news_model.pkl", "rb") as file:
        model = pickle.load(file)

    with open("vectorizer.pkl", "rb") as file:
        vectorizer = pickle.load(file)

except FileNotFoundError:

    st.error(
        "Model files not found. Please make sure "
        "'fake_news_model.pkl' and 'vectorizer.pkl' "
        "are in the same folder as App.py."
    )

    st.stop()

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown(
        "<h1>📰 Fake News Detector</h1>",
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.markdown("### 📌 About the Project")

    st.write(
        "This application uses Machine Learning and "
        "Natural Language Processing to classify news "
        "articles as Real or Fake."
    )

    st.markdown("---")

    st.markdown("### 🧠 Technologies")

    st.write("• TF-IDF Vectorization")
    st.write("• Logistic Regression")
    st.write("• Natural Language Processing")
    st.write("• Python")
    st.write("• Streamlit")

    st.markdown("---")

    st.markdown("### ⚙️ How It Works")

    st.write("1. Enter a news article.")
    st.write("2. Text is converted using TF-IDF.")
    st.write("3. The trained ML model analyzes it.")
    st.write("4. The result is displayed as Real or Fake.")

    st.markdown("---")

    st.caption("Fake News Detection Project")

# --------------------------------------------------
# MAIN HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">📰 Fake News Detector</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'AI-powered news classification using Machine Learning'
    '</div>',
    unsafe_allow_html=True
)

# --------------------------------------------------
# INFORMATION CARDS
# --------------------------------------------------

col1, col2, col3 = st.columns(3)

with col1:

    st.markdown(
        """
        <div class="info-card">
            <div class="info-title">🤖 Machine Learning</div>
            <div class="info-text">
                Uses a trained classification model to identify
                whether a news article is likely to be real or fake.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col2:

    st.markdown(
        """
        <div class="info-card">
            <div class="info-title">📝 NLP Processing</div>
            <div class="info-text">
                News text is converted into numerical features
                using TF-IDF vectorization.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col3:

    st.markdown(
        """
        <div class="info-card">
            <div class="info-title">⚡ Fast Prediction</div>
            <div class="info-text">
                Enter an article and receive a prediction
                directly from the trained model.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

# --------------------------------------------------
# ANALYSIS SECTION
# --------------------------------------------------

st.markdown(
    '<div class="section-title">🔍 Analyze a News Article</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">'
    'Paste a news headline or article below and let the model analyze it.'
    '</div>',
    unsafe_allow_html=True
)

# --------------------------------------------------
# NEWS INPUT
# --------------------------------------------------

news = st.text_area(
    "News Article",
    placeholder=(
        "Example: Scientists discovered a new planet "
        "that could support life..."
    ),
    height=220,
    label_visibility="collapsed"
)

character_count = len(news)

st.caption(f"📝 Characters: {character_count}")

# --------------------------------------------------
# ANALYZE BUTTON
# --------------------------------------------------

analyze = st.button(
    "🔎 Analyze News",
    use_container_width=True
)

# --------------------------------------------------
# PREDICTION
# --------------------------------------------------

if analyze:

    if not news.strip():

        st.warning(
            "⚠️ Please enter a news article before analyzing."
        )

    else:

        with st.spinner("Analyzing the news article..."):

            try:

                # Convert news text into TF-IDF features
                news_vector = vectorizer.transform([news])

                # Make prediction
                prediction = model.predict(news_vector)

                # 1 = Real News
                # 0 = Fake News

                if prediction[0] == 1:

                    st.markdown(
                        """
                        <div class="result-real">
                            <div class="result-title">
                                ✅ REAL NEWS
                            </div>
                            <div class="result-description">
                                The model classified this article as
                                <b>Real News</b>.
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                else:

                    st.markdown(
                        """
                        <div class="result-fake">
                            <div class="result-title">
                                ❌ FAKE NEWS
                            </div>
                            <div class="result-description">
                                The model classified this article as
                                <b>Fake News</b>.
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

            except Exception as error:

                st.error(
                    f"An error occurred while analyzing the article: {error}"
                )

# --------------------------------------------------
# EXAMPLES
# --------------------------------------------------

st.markdown("---")

st.markdown(
    '<div class="section-title">💡 Try an Example</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">'
    'You can copy one of these examples into the text box above.'
    '</div>',
    unsafe_allow_html=True
)

example1, example2 = st.columns(2)

with example1:

    st.markdown(
        """
        <div class="info-card">
            <div class="info-title">Example 1</div>
            <div class="info-text">
                Scientists announced the discovery of a new planet
                outside our solar system.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

with example2:

    st.markdown(
        """
        <div class="info-card">
            <div class="info-title">Example 2</div>
            <div class="info-text">
                A viral post claims that drinking a special mixture
                can make humans live for 200 years.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center; color:#64748b; padding:15px;">
        <b>Fake News Detector</b><br>
        Machine Learning + NLP + Streamlit
    </div>
    """,
    unsafe_allow_html=True
)