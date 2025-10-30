# LRM and ERV Missing Value Imputation

This repository contains Python implementations of the Linear Recovery Model (LRM) and Efficient Recovery Value (ERV) methods for handling missing data in time-series datasets.

## 📘 Contents
- **code/** → Python scripts for LRM and ERV algorithms
- **datasets/** → Sample datasets (e.g., population, agricultural production)
- **results/** → Evaluation metrics and recovered data outputs
- **docs/** → Supporting materials and documentation

## 🚀 Getting Started
1. Install required libraries:
   ```bash
   pip install pandas numpy scikit-learn matplotlib
   ```
2. Run the algorithms:
   ```bash
   python code/LRM_Algorithm.py
   python code/ERV_Method.py
   ```

## 🧩 Algorithms
- **LRM (Linear Recovery Model):** Uses linear interpolation with weighted neighboring values.
- **ERV (Efficient Recovery Value):** Recovers missing values based on local slope approximation.

## 📊 Evaluation Metrics
Mean Absolute Error (MAE), Root Mean Square Error (RMSE), Bias, and Mean Absolute Percentage Error (MAPE).

## 📄 License
This code is distributed under the MIT License for academic and research use.

---
Developed by: *Your Name (N. S. Bhavsar)*  
© 2025. All Rights Reserved.
