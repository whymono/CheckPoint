from PROCCESS_TEXT import Proccess_Text
from FETCH_RESULT import Fetch_Results
from CHECK_QUARY import Check_Quary


quary_text = input("Check Quary:")
open("UNPROCCESSED_TEXT", "w").write(quary_text)
Proccess_Text()
Fetch_Results(open("PROCCESSED_TEXT").read())
is_quary_true = Check_Quary().strip()


if is_quary_true == "1" :
    print("true")

else:
    print("false")


