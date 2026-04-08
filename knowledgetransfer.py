import numpy as np
import pandas as pd
def read_knowledge():
    fpath="static/knowledge_base"
    k_df=pd.read_excel(fpath+"/MH_Knowledgebase.xlsx")
    k_dict=k_df.to_dict(orient="records")
    return k_dict