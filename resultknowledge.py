import pandas as pd
from flask import session
def save_result():
    marks=session.get("total_marks")
    mental_status=""
    if marks>=0 and marks<=10:
        mental_status="Mentally Fit"
    elif marks>=11 and marks<=25:
        mental_status="Initial Impact"
    elif marks>=26 and marks<=40:
        mental_status="Moderate Stage"
    else:
        mental_status="Extreme Stage"
    fpath="static/knowledge_base"
    result_df=pd.read_excel(fpath+"/MH_Resultknowledge.xlsx")
    new_row={"Name":session.get("uname"),"Email":session.get("uemail"),"Gender":session.get("ugender"),
             "Age":session.get("uage"),"Score":session.get("total_marks"),"Status":mental_status}    # New Dictionary
    new_row_df=pd.DataFrame([new_row])      # new row         
    # Concatinating new and old dataframe
    new_result_df=pd.concat([result_df,new_row_df],ignore_index=True)      
    #Writing new dataframe into excel
    new_result_df.to_excel(fpath+"/MH_Resultknowledge.xlsx",index=False)
    #Clearing session
    session.pop("uname",None)
    session.pop("uemail",None)
    session.pop("uage",None)
    session.pop("ugender",None)
    #session.pop("total_marks",None)