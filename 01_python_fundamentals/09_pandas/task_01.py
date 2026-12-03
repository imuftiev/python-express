import pandas as pd

data = pd.Series([34,123,6456,21])
data2 = pd.Series([342,122133,6344456,2345541])
df = pd.DataFrame(columns=(data, data2))
print(df)
