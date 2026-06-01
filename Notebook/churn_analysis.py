import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r"C:\Users\Admin\OneDrive\Desktop\customer_churn_analysis\Dataset\Training.csv.csv")

plt.figure(figsize=(6,4))

sns.boxplot(x='Churn', y='Total Spend', data=df)

plt.title("Total Spend vs Churn")

plt.savefig(r"C:\Users\Admin\OneDrive\Desktop\customer_churn_analysis\Images\spend_churn.png")

plt.show()