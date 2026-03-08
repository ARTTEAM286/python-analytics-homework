import pandas as pd
import helperPrint as pt

data = {"city": ["Kyiv", "Lviv", "Odesa"], "sales": [1200, 950, 500]}

df = pd.DataFrame(data)

average_sales = df["sales"].mean()

pt.printText("Продажі по містах (тимчасова версія):","Середнє значення:", average_sales,"Це середній рівень продажів по трьох містах")

print(df)