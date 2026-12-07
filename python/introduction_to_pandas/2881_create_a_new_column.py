# Time: O(N) | Space: O(N)
# Pattern: generate column with in-place assignment
# Note: just multiply

import pandas as pd

def createBonusColumn(employees: pd.DataFrame) -> pd.DataFrame:
    employees['bonus'] = employees['salary'] * 2
    return employees