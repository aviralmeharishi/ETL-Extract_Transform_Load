# Small helpers used by the notebook in this folder.
import pandas as pd


def read_data(path):
    """Read a CSV file and tell the user if it isn't there."""
    try:
        return pd.read_csv(path)
    except FileNotFoundError:
        print(f"File not found: {path}. Keep the CSV in the same folder as the notebook.")
        raise


def rowcols(data):
    print(f"The Numbers of Rows in this Data are {data.shape[0]}")
    print(f"The Numbers of Columns in this Data are {data.shape[1]}")


def minmax(x):
    print("The Minimum Value in this column is going to be", x.min())
    print("The Maximum Value in this column is going to be", x.max())
