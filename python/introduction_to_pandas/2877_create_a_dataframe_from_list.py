# Time: O(N) | Space: O(N)
# Pattern: pd.DataFrame - ommitted indices
# Note: 


import pandas as pd

def createDataframe(student_data: List[List[int]]) -> pd.DataFrame:
    return pd.DataFrame(student_data, columns=['student_id', 'age'])