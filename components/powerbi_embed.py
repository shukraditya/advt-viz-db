import streamlit as st

def create_powerbi_embed(report_id, tenant_id, width="100%", height="541", title="Power BI Report"):
    """
    Create a Power BI embedded report iframe

    Args:
        report_id (str): Power BI report ID
        tenant_id (str): Azure AD tenant ID
        width (str): Width of the iframe (e.g., "100%", "1140px")
        height (str): Height of the iframe in pixels
        title (str): Title for the iframe

    Returns:
        str: HTML iframe code for embedding
    """

    iframe_html = f"""
    <div class="powerbi-container">
        <div style="width: 100%; display: flex; justify-content: center;">
            <iframe
                title="{title}"
                width="{width}"
                height="{height}"
                src="https://app.powerbi.com/reportEmbed?reportId={report_id}&autoAuth=true&ctid={tenant_id}"
                frameborder="0"
                allowFullScreen="true">
            </iframe>
        </div>
    </div>
    """

    return iframe_html

def display_climate_change_report(width="1140px", height="541", show_embed_code=False):
    """
    Display the specific Climate Change Power BI report

    Args:
        width (str): Width of the iframe
        height (str): Height of the iframe
        show_embed_code (bool): Whether to show the embed code
    """

    report_id = "25363704-e093-42a9-8b43-06a90020b078"
    tenant_id = "d4963ce2-af94-4122-95a9-644e8b01624d"

    # Display the iframe
    iframe_html = create_powerbi_embed(
        report_id=report_id,
        tenant_id=tenant_id,
        width=width,
        height=height,
        title="climate_change_advt"
    )

    st.markdown(iframe_html, unsafe_allow_html=True)

    # Show embed code if requested
    if show_embed_code:
        st.subheader("📋 Power BI Embed Code")

        embed_code = f'''<iframe title="climate_change_advt" width="{width}" height="{height}" src="https://app.powerbi.com/reportEmbed?reportId={report_id}&autoAuth=true&ctid={tenant_id}" frameborder="0" allowFullScreen="true"></iframe>'''

        st.code(embed_code, language='html')

        # Additional embed options
        st.subheader("📋 Alternative Embed Formats")

        # Responsive embed
        responsive_embed = f'''
<div style="position: relative; width: 100%; height: 0; padding-bottom: 56.25%;">
    <iframe
        title="climate_change_advt"
        style="position: absolute; top: 0; left: 0; width: 100%; height: 100%;"
        src="https://app.powerbi.com/reportEmbed?reportId={report_id}&autoAuth=true&ctid={tenant_id}"
        frameborder="0"
        allowFullScreen="true">
    </iframe>
</div>
        '''

        st.text_area("Responsive Embed (16:9 ratio):", value=responsive_embed, height=150)

        # JavaScript embed (for advanced users)
        js_embed = f'''
<div id="powerbi-report" style="width: {width}; height: {height}px;"></div>
<script src="https://cdn.jsdelivr.net/npm/powerbi-client@2.22.1/dist/powerbi.min.js"></script>
<script>
    var embedConfiguration = {{
        type: 'report',
        id: '{report_id}',
        embedUrl: 'https://app.powerbi.com/reportEmbed?reportId={report_id}',
        accessToken: 'YOUR_ACCESS_TOKEN_HERE',
        tokenType: models.TokenType.Embed,
        settings: {{
            panes: {{
                filters: {{
                    expanded: false,
                    visible: false
                }}
            }}
        }}
    }};

    var report = powerbi.embed(document.getElementById('powerbi-report'), embedConfiguration);
</script>
        '''

        st.text_area("JavaScript Embed (requires access token):", value=js_embed, height=200)

def create_custom_powerbi_embed():
    """
    Create a custom Power BI embed with user inputs
    """
    st.subheader("🔧 Custom Power BI Embed")

    col1, col2 = st.columns(2)

    with col1:
        custom_report_id = st.text_input("Report ID:", placeholder="Enter your Power BI report ID")
        custom_tenant_id = st.text_input("Tenant ID:", placeholder="Enter your Azure AD tenant ID")

    with col2:
        custom_width = st.selectbox("Width:", ["100%", "1140px", "800px", "600px", "Custom"])
        if custom_width == "Custom":
            custom_width = st.text_input("Custom Width:", placeholder="e.g., 1200px or 90%")

        custom_height = st.number_input("Height (px):", min_value=300, max_value=1000, value=541)

    custom_title = st.text_input("Title:", value="Power BI Report")

    if custom_report_id and custom_tenant_id:
        if st.button("Generate Custom Embed"):
            iframe_html = create_powerbi_embed(
                report_id=custom_report_id,
                tenant_id=custom_tenant_id,
                width=custom_width,
                height=str(custom_height),
                title=custom_title
            )

            st.markdown("**Preview:**")
            st.markdown(iframe_html, unsafe_allow_html=True)

            st.markdown("**Embed Code:**")
            embed_code = f'''<iframe title="{custom_title}" width="{custom_width}" height="{custom_height}" src="https://app.powerbi.com/reportEmbed?reportId={custom_report_id}&autoAuth=true&ctid={custom_tenant_id}" frameborder="0" allowFullScreen="true"></iframe>'''
            st.code(embed_code, language='html')

def powerbi_embed_help():
    """
    Display help information for Power BI embedding
    """
    st.subheader("❓ Power BI Embedding Help")

    with st.expander("How to get your Power BI Report ID and Tenant ID"):
        st.markdown("""
        **Finding your Report ID:**
        1. Open your Power BI report in the browser
        2. Look at the URL: `https://app.powerbi.com/groups/.../reports/{REPORT_ID}/...`
        3. Copy the GUID between `/reports/` and the next `/`

        **Finding your Tenant ID:**
        1. Go to Azure Portal (portal.azure.com)
        2. Navigate to Azure Active Directory
        3. Go to Properties
        4. Copy the "Tenant ID" value

        Or alternatively:
        1. In Power BI, go to Settings > Admin Portal
        2. Check the tenant information in the URL or settings
        """)

    with st.expander("Embedding Requirements and Permissions"):
        st.markdown("""
        **Requirements:**
        - Power BI Pro or Premium license
        - Report must be published to Power BI Service
        - Appropriate sharing permissions set
        - Valid Azure AD authentication

        **Common Issues:**
        - **Authentication errors**: Ensure the report is shared properly
        - **Loading issues**: Check network connectivity and firewall settings
        - **Display problems**: Verify iframe dimensions and container sizing
        """)

    with st.expander("Advanced Embedding Options"):
        st.markdown("""
        **URL Parameters:**
        - `&autoAuth=true`: Automatic authentication
        - `&navContentPaneEnabled=false`: Hide navigation pane
        - `&filterPaneEnabled=false`: Hide filter pane
        - `&pageName=ReportSection`: Load specific page

        **Security Considerations:**
        - Use HTTPS for all embedded content
        - Implement proper Content Security Policy (CSP)
        - Consider using embed tokens for public websites
        """)

def powerbi_css_styles():
    """
    Return CSS styles for Power BI embedding
    """
    return """
    <style>
    .powerbi-container {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 12px;
        margin: 1rem 0;
        box-shadow: 0 4px 12px rgba(0,0,0,0.1);
    }
    .powerbi-container iframe {
        border-radius: 8px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.15);
    }
    .powerbi-responsive {
        position: relative;
        width: 100%;
        height: 0;
        padding-bottom: 56.25%; /* 16:9 aspect ratio */
    }
    .powerbi-responsive iframe {
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
    }
    </style>
    """