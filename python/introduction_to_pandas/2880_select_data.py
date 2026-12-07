# Time: O(N) | Space: O(N)
# Pattern: df.loc[condition of the row, lists of the columns]
# Note: better than df[cond][cols]

import pandas as pd

def selectData(students: pd.DataFrame) -> pd.DataFrame:
    return students.loc[students['student_id'] == 101, ['name', 'age']]