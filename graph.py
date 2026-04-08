import pandas as pd
import matplotlib
matplotlib.use('Agg')      # Use a non-GUI backend for Flask
import matplotlib.pyplot as plt
def create_graphs():
    fpath = "static/knowledge_base"
    result_df = pd.read_excel(fpath + "/MH_Resultknowledge.xlsx")
    # Creating genderwise mental health chart
    gender_wise_df = result_df.groupby(["Gender", "Status"]).size().sort_index(ascending=True)
    gender_wise_df.plot(kind="pie", ylabel="", figsize=(6, 4),autopct='%1.1f%%' ,colors=["red", "blue", "green", "yellow", "orange", "pink", "violet", "olive"])
    plt.title("Genderwise Mental Health Chart", color="navy", fontsize=18, fontweight="bold", fontstyle="oblique", fontfamily="serif")
    plt.tight_layout()
    plt.savefig("static/graph/mental_pie.png")
    plt.close()        # Important to avoid overlapping figures
    # Generating agewise graph
    bins = [10, 20, 30, 40, 50, 60, 120]
    labels_range = ["11-20", "21-30", "31-40", "41-50", "51-60", "61-100"]
    result_df["Age_Range"] = pd.cut(result_df["Age"], bins=bins, labels=labels_range)
    agewise_df = result_df.groupby(['Age_Range', 'Status']).size().unstack(sort=True)
    agewise_df.plot(kind='bar', figsize=(8, 6))
    plt.title("Agewise Mental Health Chart", color="navy", fontsize=18, fontweight="bold", fontstyle="oblique", fontfamily="serif")
    plt.xlabel("Age")
    plt.ylabel("Mental Status")
    plt.legend(["Mentally Fit", "Initial", "Moderate", "Extreme"])
    plt.tight_layout()
    plt.savefig("static/graph/mental_bar.png")
    plt.close()      # Always close after saving