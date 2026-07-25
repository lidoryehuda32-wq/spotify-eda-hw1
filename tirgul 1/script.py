import pandas as pd

# טעינת הקובץ (אם הוא באותה תיקייה של הנוטבוק)
diamonds_df = pd.read_csv("diamonds.csv", sep=",", index_col=0)

# הצגת הטבלה
diamonds_df.head()