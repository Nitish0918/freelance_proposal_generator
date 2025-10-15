# app.py
import streamlit as st
from modules.parser import extract_budget_and_timeline, summarize_requirements
from modules.utils import estimate_price, sanitize_text
from modules.generator import generate_proposal
from dotenv import load_dotenv
import os

load_dotenv()  # loads .env if present

st.set_page_config(page_title="✍️ Freelance Proposal Generator", layout="wide")
st.title("✍️ Freelance Proposal Generator")
st.caption("Paste a job post (Upwork/Fiverr/LinkedIn) and get a tailored proposal instantly.")

with st.expander("Instructions", expanded=False):
    st.write("""
    1. Paste the full job post or link text.  
    2. Choose tone and role summary.  
    3. Adjust pricing suggestion if you want.  
    4. Click **Generate Proposal**.
    """)

col1, col2 = st.columns([3, 1])

with col1:
    job_post = st.text_area("Paste job post here", height=320, placeholder="Paste full job description from Upwork / Fiverr / LinkedIn")
    tone = st.selectbox("Tone", ["Professional", "Friendly & Confident", "Formal", "Direct & Short"], index=0)
    role_summary = st.text_input("Your short role summary / skills (comma separated)", placeholder="e.g., 'Senior Python developer, contract law knowledge, NLP experience'")

with col2:
    st.markdown("### Price / Timeline (auto-detected)")
    parsed = extract_budget_and_timeline(job_post or "")
    st.json(parsed)
    price_suggestion = estimate_price(parsed, hourly_rate=30)
    st.write(f"**Suggested:** {price_suggestion['currency']} {price_suggestion['recommended']}  (low {price_suggestion['low']} - high {price_suggestion['high']})")
    override_price = st.text_input("Override suggested price (optional)", placeholder=f"{price_suggestion['currency']} {price_suggestion['recommended']}")
    extras = st.text_area("Extras / Notes (optional)", height=120, placeholder="Any client specifics to emphasize, e.g., fixed-price, API access, NDA required")

if st.button("Generate Proposal"):
    if not job_post.strip():
        st.warning("Please paste a job post first.")
    else:
        with st.spinner("Generating proposal..."):
            job_text = sanitize_text(job_post)
            role = sanitize_text(role_summary) or summarize_requirements(job_post)
            # If override, try to parse; simple fallback:
            if override_price.strip():
                try:
                    parts = override_price.strip().split()
                    suggested = int(parts[-1].replace(",", ""))
                    currency = parts[0] if not parts[-1].isdigit() else price_suggestion["currency"]
                    price_suggestion["recommended"] = suggested
                    price_suggestion["currency"] = currency
                except:
                    # ignore parse errors
                    pass
            prop = generate_proposal(job_text, tone, role, price_suggestion, extras)
        st.subheader("Generated Proposal")
        st.write(prop)
        st.download_button("Download proposal (.txt)", prop, file_name="proposal.txt")
