# Practice client 1: Retail sales

**Practice brief:** A fictional small retailer wants to compare revenue and profit across products, categories, regions, and months.

**Dashboard:** Revenue, profit, orders, profit margin, monthly trends, regional revenue, category mix, and product comparison. Region, category, and date filters are included.

**Files:** `app.py` dashboard · `data.csv` sample data · `preview.png` visual preview.

**Run:** In this folder, install once with `python -m pip install streamlit pandas plotly`, then start with `streamlit run app.py`.

**Data note:** Fictional generated sample data for portfolio practice, not a real business dataset.

## Hosting setup

This folder is prepared for Streamlit Community Cloud: `requirements.txt` lists the app packages, and `app.py` locates `data.csv` alongside itself. To publish, upload these project files to a GitHub repository, then choose `app.py` as the entrypoint in Streamlit Community Cloud. A public deployment makes the dashboard accessible by link, so only use this sample dataset unless you have client approval and an appropriate private hosting arrangement.
