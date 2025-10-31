# Advanced Data Visualization Dashboard

A comprehensive Streamlit application for creating interactive data visualizations with iframe embedding support.

## Features

- 📊 Interactive time series charts
- 📈 Category performance analysis
- 🌍 Geographic data visualization
- 📋 Statistical summaries
- 🔄 Real-time data updates
- 📤 Iframe embedding capabilities
- 📁 Multiple data source support (CSV upload, API endpoints)
- 🎨 Customizable themes and layouts

## Installation

1. **Clone or download this repository**

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   streamlit run app.py
   ```

4. **Open your browser and navigate to:**
   ```
   http://localhost:8501
   ```

## Project Structure

```
advt-viz/
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── components/
│   └── advanced_charts.py         # Advanced chart components
├── .streamlit/
│   └── config.toml                # Streamlit configuration
├── README.md                       # This file
└── data/                          # (Optional) Data files directory
```

## Usage

### Basic Usage

1. Launch the application using `streamlit run app.py`
2. Use the sidebar to configure data sources and visualization options
3. Select which charts to display using the multiselect widget
4. Interact with the visualizations using Plotly's built-in controls

### Data Sources

The application supports three data input methods:

1. **Sample Data**: Pre-generated sample data for testing
2. **CSV Upload**: Upload your own CSV files through the sidebar
3. **API Endpoint**: Connect to REST APIs that return JSON data

### Iframe Embedding

1. Enable "Iframe Embedding" in the sidebar
2. Configure the iframe dimensions
3. Copy the generated HTML embed code
4. Paste into your website or application

### Advanced Features

The application includes several advanced visualization types:
- Correlation heatmaps
- 3D scatter plots
- Animated time series
- Sunburst charts
- Waterfall charts
- Radar charts
- Treemaps
- Parallel coordinates

## Configuration

### Streamlit Configuration

The `.streamlit/config.toml` file contains:
- Server settings (port, address)
- Theme customization
- Performance optimizations
- CORS settings for embedding

### Custom Themes

Modify the `[theme]` section in `config.toml`:
```toml
[theme]
primaryColor = "#667eea"
backgroundColor = "#ffffff"
secondaryBackgroundColor = "#f0f2f6"
textColor = "#262730"
```

## Deployment

### Local Development
```bash
streamlit run app.py
```

### Production Deployment

#### Streamlit Cloud
1. Push code to GitHub repository
2. Connect repository to Streamlit Cloud
3. Deploy with one click

#### Docker Deployment
```dockerfile
FROM python:3.9-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.address", "0.0.0.0"]
```

#### Heroku Deployment
1. Create `Procfile`:
   ```
   web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
   ```

2. Deploy:
   ```bash
   git push heroku main
   ```

## API Integration

To connect to external APIs:

1. Select "API Endpoint" in the data source dropdown
2. Enter your API URL
3. Ensure the API returns JSON data compatible with pandas

Example API response format:
```json
{
  "date": ["2024-01-01", "2024-01-02"],
  "revenue": [1000, 1100],
  "users": [50, 55]
}
```

## Customization

### Adding New Chart Types

1. Create new functions in `components/advanced_charts.py`
2. Import and use in `app.py`
3. Add to the chart selection multiselect

### Custom Styling

Add CSS in the `st.markdown()` sections of `app.py`:
```python
st.markdown("""
<style>
.custom-class {
    /* Your styles here */
}
</style>
""", unsafe_allow_html=True)
```

## Troubleshooting

### Common Issues

1. **Import Errors**: Ensure all dependencies are installed with `pip install -r requirements.txt`

2. **Port Conflicts**: Change the port in `.streamlit/config.toml` if 8501 is busy

3. **Data Loading Issues**: Check that CSV files have proper headers and data types

4. **Iframe Embedding Problems**: Ensure CORS is enabled and the parent site allows iframes

### Performance Optimization

- Use `@st.cache_data` for expensive computations
- Limit data size for large datasets
- Enable compression in config.toml

## Dependencies

- streamlit: Web framework
- pandas: Data manipulation
- numpy: Numerical computing
- plotly: Interactive visualizations
- matplotlib: Static plots
- seaborn: Statistical visualizations

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For issues and questions:
1. Check the troubleshooting section
2. Review Streamlit documentation
3. Create an issue in the repository