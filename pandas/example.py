import pandas as pd

# data = {
#     "calories" : [420, 380, 250],
#     "duration" : [50, 45, 40]
# }
# c = pd.DataFrame(data)
# print(pd.options.display.max_rows)
# print(c)

# pd.options.display.max_rows = 9999
df = pd.read_csv('pandas/bank.csv')
new_df = df.dropna()
print(new_df.to_string())
# print(df.to_string())
# print(df.info())
