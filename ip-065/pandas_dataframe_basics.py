"""
CBSE Class 12 Informatics Practices (065) - Pandas DataFrame practice
Covers: creating a DataFrame, adding a column, loc/iloc, filtering, CSV export.
Notes: https://csip12.in/notes/class-12-informatics-practices
Solved board questions: https://csip12.in/solved-questions/ip/pandas-series-dataframe
"""

import pandas as pd

data = {
    "Name": ["Aarav", "Diya", "Kabir", "Meera"],
    "CS_Marks": [92, 88, 76, 95],
    "IP_Marks": [89, 94, 81, 91],
}
df = pd.DataFrame(data, index=["S1", "S2", "S3", "S4"])

# Add a computed column
df["Total"] = df["CS_Marks"] + df["IP_Marks"]

print("Full DataFrame:\n", df)
print("\nloc (labels S2 to S3, both included):\n", df.loc["S2":"S3", ["Name", "Total"]])
print("\niloc (positions 0 and 1, end excluded):\n", df.iloc[0:2, 0:2])
print("\nTotal above 180:\n", df[df["Total"] > 180])

# Export to CSV without the index column
# df.to_csv("student_scores.csv", index=False)
