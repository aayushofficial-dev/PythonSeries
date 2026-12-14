import pandas as pd

data = {
    "calories" : [420, 380, 250],
    "duration" : [50, 45, 40]
}
c = pd.DataFrame(data)
print(pd.options.display.max_rows)
print(c)

