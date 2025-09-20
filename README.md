# Sea Level Predictor

## Overview
This project analyzes global average sea level rise since 1880 and predicts sea level in 2050 using Python. The analysis uses historical data to create visualizations and fit linear regression lines to estimate future trends.  

Two lines of best fit are plotted:  
1. **1880–2014:** Based on all available data.  
2. **2000–2014:** Based on recent data to capture current trends.  

---

## Dataset
The dataset comes from the **US Environmental Protection Agency (EPA)**, CSIRO, and NOAA:  
- **File:** `epa-sea-level.csv`  
- **Source:** [EPA Sea Level Data](https://github.com/freeCodeCamp/boilerplate-sea-level-predictor/raw/main/epa-sea-level.csv)  
- **Columns:**  
  - `Year` – Year of observation  
  - `CSIRO Adjusted Sea Level` – Sea level (inches) adjusted for climate factors  

---

## Tools & Libraries
- **Python 3**  
- **Pandas** – Data manipulation  
- **Matplotlib** – Data visualization  
- **SciPy** – Linear regression  
- **Pytest** – Unit testing  


---

## How to Run Locally

1. Clone the repository:  
   ```bash
   git clone https://github.com/<your-username>/sea-level-predictor.git
   cd sea-level-predictor
2. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   venv\Scripts\Activate.bat
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
4. Run the script to generate plots:
   ```bash
   python main.py
5. Optional: Run unit tests
    ```bash
   pytest -q
