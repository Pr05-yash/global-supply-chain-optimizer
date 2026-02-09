 🌐 Global Supply Chain Optimization Suite

A production-grade decision support tool designed for MNC logistics. This project uses *Predictive Analytics* to forecast regional demand and *Linear Programming* to minimize global shipping costs.

## 🚀 Features
- *Dynamic Dashboard:* Real-time visualization of global demand using Streamlit.
- *Demand Forecasting:* Processes the DataCo Smart Supply Chain dataset to identify regional trends.
- *Mathematical Optimization:* Uses the PuLP library to solve the "Transportation Problem," ensuring the lowest cost-to-serve.
- *Automated Ingestion:* Modular script architecture for easy scaling to cloud databases.

## 🛠️ Tech Stack
- *Language:* Python 3.10+
- *Libraries:* Pandas, Plotly, Scikit-learn
- *Optimization Engine:* PuLP (Linear Programming)
- *Deployment:* Streamlit

## 📂 Project Structure
- app.py: Main dashboard entry point.
- src/: Core logic including the optimizer and data processor.
- data/: Project datasets (Raw and Processed).
- requirements.txt: Environment dependencies.

## 🚦 How to Run
1. Clone the repo: git clone https://github.com/YOUR_USERNAME/Global-Supply-Chain-Opt.git
2. Install dependencies: pip install -r requirements.txt
3. Run the app: streamlit run app.py