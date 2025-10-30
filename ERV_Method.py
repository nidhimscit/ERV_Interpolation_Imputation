# ERV_Method.py
import pandas as pd
import numpy as np

def efficient_recovery_value(x_values, y_values):
    recovered = y_values.copy()
    for i in range(1, len(y_values) - 1):
        if pd.isnull(y_values[i]):
            slope = (y_values[i+1] - y_values[i-1]) / (x_values[i+1] - x_values[i-1])
            recovered[i] = y_values[i-1] + slope * (x_values[i] - x_values[i-1])
    return recovered

if __name__ == "__main__":
    print("Efficient Recovery Value (ERV) - Demo")
