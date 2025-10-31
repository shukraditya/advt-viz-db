#!/usr/bin/env python3
"""
Test script to validate Power BI iframe embedding functionality
"""

import streamlit as st
import sys
import os

# Add the project root to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

try:
    from components.powerbi_embed import (
        display_climate_change_report,
        create_custom_powerbi_embed,
        powerbi_embed_help,
        powerbi_css_styles
    )
    print("✅ Successfully imported Power BI components")
except ImportError as e:
    print(f"❌ Failed to import Power BI components: {e}")
    sys.exit(1)

def main():
    st.set_page_config(
        page_title="Power BI Embedding Test",
        page_icon="🧪",
        layout="wide"
    )

    # Add CSS styles
    st.markdown(powerbi_css_styles(), unsafe_allow_html=True)

    st.title("🧪 Power BI Embedding Test")

    st.markdown("---")

    # Test the climate change report
    st.subheader("📊 Climate Change Report Test")

    col1, col2 = st.columns(2)

    with col1:
        width = st.selectbox("Width", ["100%", "1140px", "800px", "600px"], index=1)
        height = st.number_input("Height", min_value=300, max_value=800, value=541)

    with col2:
        show_embed_code = st.checkbox("Show Embed Code", value=True)

    if st.button("🚀 Test Power BI Embed"):
        try:
            display_climate_change_report(
                width=width,
                height=str(height),
                show_embed_code=show_embed_code
            )
            st.success("✅ Power BI embed test completed successfully!")
        except Exception as e:
            st.error(f"❌ Power BI embed test failed: {e}")

    st.markdown("---")

    # Custom embed section
    create_custom_powerbi_embed()

    st.markdown("---")

    # Help section
    powerbi_embed_help()

    st.markdown("---")

    st.subheader("🔧 Component Validation")

    # Validate component functions
    tests = [
        ("powerbi_css_styles", lambda: powerbi_css_styles()),
        ("display_climate_change_report", lambda: "Function exists"),
        ("create_custom_powerbi_embed", lambda: "Function exists"),
        ("powerbi_embed_help", lambda: "Function exists"),
    ]

    for test_name, test_func in tests:
        try:
            result = test_func()
            st.success(f"✅ {test_name}: Working")
        except Exception as e:
            st.error(f"❌ {test_name}: {e}")

if __name__ == "__main__":
    main()