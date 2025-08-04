
#
# Project: Sales Forecasting with Linear Regression
#
# This script loads sales data from a CSV file, preprocesses it, and
# uses a Linear Regression model to predict future sales revenue.
# The results are visualized in a plot showing actual sales,
# the regression line, and future predictions.
#

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import warnings

# Suppress all warnings to keep the output clean
warnings.filterwarnings('ignore')

def sales_forecasting():
    """
    Performs sales forecasting using a linear regression model on historical data.

    The function loads a CSV, preprocesses the data, trains a model,
    and visualizes the results with future predictions.
    """
    print("--- Starting Sales Forecasting ---")

    # 1. Load the dataset
    try:
        # Load the Excel file. The user specified the filename in the prompt.
        file_path = '/content/sales_data.xlsx'
        df = pd.read_excel(file_path) # Changed from pd.read_csv to pd.read_excel
        print(f"Dataset '{file_path}' loaded successfully.")
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found. Please ensure the file is in the correct location.")
        return

    # Display the first few rows to confirm it's loaded correctly
    print("\nInitial data snapshot:")
    print(df.head())

    # 2. Preprocess the data
    print("\nPreprocessing data...")

    # Convert 'Date' column to datetime objects
    df['Date'] = pd.to_datetime(df['Date'])

    # Check for and handle any missing values
    if df.isnull().any().any():
        print("Warning: Missing values found. Dropping rows with missing values.")
        df.dropna(inplace=True)
    else:
        print("No missing values found.")

    # Check for and handle any duplicate rows
    if df.duplicated().any():
        print("Warning: Duplicate rows found. Dropping duplicate rows.")
        df.drop_duplicates(inplace=True)
    else:
        print("No duplicate rows found.")

    # Sort the data by date to ensure the time series is in order
    df.sort_values('Date', inplace=True)

    # Create a numerical feature for the date. We'll use the number of days
    # since the first date in the dataset. This is a crucial step for regression.
    first_date = df['Date'].min()
    df['Days'] = (df['Date'] - first_date).dt.days

    # 3. Prepare data for the model
    # Define the feature (X) and the target (y)
    # The feature X must be a 2D array, so we reshape it.
    X = df['Days'].values.reshape(-1, 1)
    y = df['Revenue'].values

    # 4. Apply Linear Regression
    print("\nApplying Linear Regression model...")
    model = LinearRegression()

    # Train the model with the prepared data
    model.fit(X, y)

    # Predict the revenue for the historical data
    y_pred_historical = model.predict(X)

    # 5. Forecast future sales
    # Get the last date in our dataset
    last_date = df['Date'].max()

    # Create a range of future dates for the forecast (e.g., next 60 days)
    future_dates = pd.date_range(start=last_date, periods=61, freq='D')
    future_days = np.array([(date - first_date).days for date in future_dates]).reshape(-1, 1)

    # Predict the revenue for the future dates
    y_pred_future = model.predict(future_days)

    # Combine the forecast into a DataFrame for a clean tabular output
    forecast_df = pd.DataFrame({
        'Date': future_dates,
        'Predicted_Revenue': y_pred_future
    })

    print("\n--- Forecast for the next 60 days ---")
    print(forecast_df.to_string())

    # 6. Plot the results
    print("\nGenerating plot of actual vs. predicted sales...")
    plt.style.use('seaborn-v0_8-whitegrid')
    plt.figure(figsize=(15, 8))

    # Plot actual sales data
    plt.scatter(df['Date'], y, color='blue', label='Actual Sales', alpha=0.6, s=50)

    # Plot the linear regression line for historical data
    plt.plot(df['Date'], y_pred_historical, color='red', linewidth=2, label='Linear Regression Line')

    # Plot the forecasted sales for the future
    plt.plot(future_dates, y_pred_future, color='green', linestyle='--', linewidth=2, label='Forecasted Sales')

    # Add plot labels, title, and legend
    plt.title('Sales Forecasting with Linear Regression', fontsize=18)
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('Revenue', fontsize=12)
    plt.legend(fontsize=10)
    plt.grid(True)

    # Rotate x-axis date labels for better readability
    plt.xticks(rotation=45)
    plt.tight_layout()

    # Save the plot to a file
    plot_filename = 'sales_forecast_plot.png'
    plt.savefig(plot_filename)
    print(f"\nPlot saved to '{plot_filename}'")

    # Display the plot
    plt.show()

    print("\n--- Sales Forecasting Complete ---")


if __name__ == '__main__':
    sales_forecasting()