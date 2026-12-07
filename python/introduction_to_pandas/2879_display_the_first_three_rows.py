# Time: O(1) | Space: O(1)
# Pattern: DataFrame.head(n) -> parse n rows from the top
# Note: if total row < 3, return only existing rows


import pandas as pd

def selectFirstRows(employees: pd.DataFrame) -> pd.DataFrame:
    return employees.head(3)