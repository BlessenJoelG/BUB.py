"""RUN COMMAND 'pip install pywhatkit' """
import pywhatkit as pwk
n = int(input("Enter number of messages you want to send"))
try:
    for _ in range(n):
        pwk.sendwhatmsg_instantly("+919392059494", "Hi ra Coder!,First time library use chesthey ela untadho chusva....intha kick isthadhi",4,False,3)
    print("Message Sent Instantly!")
except Exception as e:
    print(f"An error occurred: {e}")
