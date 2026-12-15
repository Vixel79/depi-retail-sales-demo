# Practice client 1: Retail sales

**Practice brief:** A fictional small retailer wants to compare revenue and profit across products, categories, regions, and months.

**Dashboard:** Revenue, profit, orders, profit margin, monthly trends, regional revenue, category mix, and product comparison. Region, category, and date filters are included.

**Files:** `app.py` dashboard · `data.csv` sample data · `preview.png` visual preview.

**Run:** In this folder, install once with `python -m pip install streamlit pandas plotly`, then start with `streamlit run app.py`.

**Data note:** Fictional generated sample data for portfolio practice, not a real business dataset.

## Hosting setup

The Python app is prepared for Streamlit Community Cloud: `requirements.txt` lists its packages, and `app.py` locates `data.csv` alongside itself. This repository also includes `index.html` and a local `plotly.min.js` file for a browser-only version that can be hosted from GitHub Pages. Both versions use generated fictional sample data. For client data, use only a client-approved private hosting arrangement.
