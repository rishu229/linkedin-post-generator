import streamlit as st
from few_shot import FewShotPosts
from post_generator import generate_post

length_options = ["Short", "Medium", "Long"]
language_options = ["English", "Hinglish"]


def main():
    st.set_page_config(page_title="LinkedIn Post Generator", layout="wide")
    st.markdown("""
    <style>

    /* Google Font */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');

    html, body, [class*="css"] {
        font-family: 'Poppins', sans-serif;
    }

    /* Background */
    .stApp{
        background:
        radial-gradient(circle at top left,#5B4BFF 0%,transparent 30%),
        radial-gradient(circle at bottom right,#00C6FF 0%,transparent 30%),
        linear-gradient(135deg,#070B18,#0F172A,#030712);
        color:white;
    }

    /* Header */
    h1,h2,h3{
        color:white;
        font-weight:700;
    }

    /* Glass Card */
    .block-container{
        background:rgba(255,255,255,0.05);
        backdrop-filter:blur(18px);
        border-radius:22px;
        border:1px solid rgba(255,255,255,.12);
        padding:2rem;
        margin-top:2rem;
        box-shadow:0 8px 40px rgba(0,0,0,.35);
    }

    /* Selectboxes */
    div[data-baseweb="select"]{
        background:rgba(255,255,255,.08);
        border-radius:14px;
        transition:.3s;
    }

    div[data-baseweb="select"]:hover{
        transform:translateY(-2px);
        box-shadow:0 0 18px rgba(120,130,255,.45);
    }

    /* Button */
    .stButton>button{

        width:100%;
        height:55px;

        border:none;

        border-radius:14px;

        background:linear-gradient(
        90deg,
        #6366F1,
        #8B5CF6,
        #06B6D4);

        color:white;

        font-size:18px;

        font-weight:600;

        transition:.35s;

        box-shadow:0 8px 30px rgba(99,102,241,.35);

    }

    .stButton>button:hover{

        transform:translateY(-3px) scale(1.02);

        box-shadow:0 12px 45px rgba(99,102,241,.6);

    }

    /* Text Area */

    textarea{

        background:rgba(255,255,255,.06)!important;

        border-radius:18px!important;

        border:1px solid rgba(255,255,255,.15)!important;

        color:white!important;

    }

    /* Success box */

    .stAlert{

        border-radius:18px;

    }

    /* Sidebar */

    section[data-testid="stSidebar"]{

        background:rgba(15,23,42,.75);

        backdrop-filter:blur(18px);

    }

    /* Hide Streamlit footer */

    footer{
    visibility:hidden;
    }

    header{
    background:transparent;
    }

    </style>
    """, unsafe_allow_html=True)
    st.markdown("""
    <style>

    .main-title{
        text-align:center;
        font-size:72px;
        font-weight:800;
        letter-spacing:-3px;
        line-height:1;
        margin-top:10px;
        margin-bottom:8px;

        color:#F8FAFC;

        font-family:Inter, -apple-system, BlinkMacSystemFont,
        "Segoe UI", sans-serif;

        text-shadow:0px 0px 18px rgba(255,255,255,0.08);
    }

    .ai{
        color:#7C5CFF;
    }

    .subtitle{

        text-align:center;

        color:#94A3B8;

        font-size:18px;

        font-weight:400;

        letter-spacing:1px;

        margin-bottom:35px;

    }

    .line{

        width:120px;

        height:2px;

        background:linear-gradient(90deg,
        transparent,
        #7C5CFF,
        transparent);

        margin:auto;

        margin-bottom:35px;

        opacity:.8;

    }

    </style>

    <div class="main-title">
    LinkedIn <span class="ai">AI</span> Post Generator
    </div>

    <div class="subtitle">
    Craft intelligent, high-impact LinkedIn content in seconds
    </div>

    <div class="line"></div>

    """, unsafe_allow_html=True)

    fs = FewShotPosts()
    tags = fs.get_tags()

    col1, col2, col3 = st.columns(3)

    with col1:
        selected_tag = st.selectbox(
            "Topic",
            options=tags
        )

    with col2:
        selected_length = st.selectbox(
            "Length",
            options=length_options
        )

    with col3:
        selected_language = st.selectbox(
            "Language",
            options=language_options
        )

    if st.button("Generate"):
        with st.spinner("Generating post..."):
            post = generate_post(
                length=selected_length,
                language=selected_language,
                tag=selected_tag
            )

        st.success("Post generated successfully!")
        st.markdown("### ✨ Generated Post")

        st.text_area(
            "",
            value=post,
            height=420
        )


if __name__ == "__main__":
    main()