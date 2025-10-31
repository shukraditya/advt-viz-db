import streamlit as st

# Configure page
st.set_page_config(
    page_title="Climate Change and Environmental Science",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS - Dark Climate Theme
st.markdown("""
<style>
    /* Dark mode base styling */
    .stApp {
        background: linear-gradient(135deg, #0f2027 0%, #203a43 25%, #2c5364 100%);
        color: #ffffff;
    }

    /* Hide Streamlit elements */
    #MainMenu {visibility: hidden;}
    .stDeployButton {display:none;}
    footer {visibility: hidden;}
    .stAppHeader {visibility: hidden;}

    /* Main header with climate theme */
    .climate-header {
        text-align: center;
        padding: 3rem 2rem;
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 25%, #1e8449 50%, #239b56 75%, #27ae60 100%);
        border-radius: 20px;
        margin-bottom: 2rem;
        box-shadow: 0 8px 32px rgba(0,0,0,0.3);
        position: relative;
        overflow: hidden;
    }

    .climate-header::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs><pattern id="grid" width="10" height="10" patternUnits="userSpaceOnUse"><path d="M 10 0 L 0 0 0 10" fill="none" stroke="rgba(255,255,255,0.1)" stroke-width="0.5"/></pattern></defs><rect width="100" height="100" fill="url(%23grid)"/></svg>');
        opacity: 0.3;
    }

    .climate-header h1 {
        margin: 0;
        font-size: 3.5rem;
        font-weight: 700;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
        position: relative;
        z-index: 1;
    }

    .climate-header p {
        margin: 1rem 0 0 0;
        font-size: 1.4rem;
        opacity: 0.9;
        position: relative;
        z-index: 1;
    }

    /* Power BI container with earth tones */
    .powerbi-container {
        background: linear-gradient(145deg, #1a252f 0%, #2c3e50 100%);
        padding: 2rem;
        border-radius: 20px;
        margin: 2rem auto;
        box-shadow:
            0 10px 40px rgba(0,0,0,0.4),
            inset 0 1px 0 rgba(255,255,255,0.1);
        border: 1px solid rgba(52, 152, 219, 0.3);
        max-width: 1200px;
    }

    .powerbi-container iframe {
        border-radius: 15px;
        box-shadow: 0 8px 25px rgba(0,0,0,0.3);
        border: 2px solid rgba(46, 204, 113, 0.3);
        transition: all 0.3s ease;
    }

    .powerbi-container iframe:hover {
        box-shadow: 0 12px 35px rgba(46, 204, 113, 0.2);
        border-color: rgba(46, 204, 113, 0.6);
    }

    /* Climate-themed particles effect */
    .climate-particles {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        pointer-events: none;
        z-index: -1;
        background-image:
            radial-gradient(circle at 20% 80%, rgba(46, 204, 113, 0.1) 0%, transparent 50%),
            radial-gradient(circle at 80% 20%, rgba(52, 152, 219, 0.1) 0%, transparent 50%),
            radial-gradient(circle at 40% 40%, rgba(155, 89, 182, 0.1) 0%, transparent 50%);
    }

    /* Responsive design */
    @media (max-width: 768px) {
        .climate-header h1 {
            font-size: 2.5rem;
        }
        .climate-header p {
            font-size: 1.1rem;
        }
        .powerbi-container {
            padding: 1rem;
            margin: 1rem;
        }
    }
</style>
""", unsafe_allow_html=True)

def main():
    # Add climate particles background
    st.markdown('<div class="climate-particles"></div>', unsafe_allow_html=True)

    # Header
    st.markdown("""
    <div class="climate-header">
        <h1>🌍 Climate Change and Environmental Science</h1>
        <p>🌱 Interactive Data Visualization Dashboard 🌿</p>
    </div>
    """, unsafe_allow_html=True)

    # Power BI iframe
    powerbi_iframe = """
    <div class="powerbi-container">
        <div style="width: 100%; display: flex; justify-content: center;">
            <iframe
                title="climate_change_advt"
                width="1140"
                height="541"
                src="https://app.powerbi.com/reportEmbed?reportId=25363704-e093-42a9-8b43-06a90020b078&autoAuth=true&ctid=d4963ce2-af94-4122-95a9-644e8b01624d"
                frameborder="0"
                allowFullScreen="true">
            </iframe>
        </div>
    </div>
    """

    st.markdown(powerbi_iframe, unsafe_allow_html=True)

if __name__ == "__main__":
    main()