#1) Mesurer le churn (global + par abonnement)
#Problème. La direction veut connaître le taux d’attrition global et par type 
# d’abonnement.

# from <ficher ou library> import <fonction ou class>
from spotify import dataset

churners = 0 # nombre de perssonnes qui ont quitté le service 
total_users = 0 # nombre total de perssonnes dans le dataset

# for <élément> in <itérable>
for record in dataset:
    total_users = total_users + 1 

    if record["is_churned"] == "1":
        churners = churners + 1

churn_percentage = (churners / total_users) * 100
    

print(f"Taux d'attrition globale : {churn_percentage:.2f}%")   


