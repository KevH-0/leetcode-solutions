# Time: O(1) | Space: O(1)
# Pattern: DataFrame.shape 
# Note: DataFrame.shape -> return tuple of the shape of the dimensions, DataFrame.size -> return the number of the data


import pandas as pd

def getDataframeSize(players: pd.DataFrame) -> List[int]:
    return list(players.shape)

    #return [len(players), len(players.columns)]