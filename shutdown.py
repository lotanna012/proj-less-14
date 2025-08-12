import os
import platform
def shutdown():
    system_name=platform.system()
    if system_name== "windows":
        os.system("shutdown /s /t /o")
    elif system_name=="linux" or system_name=="darwin":
        os.system("shutdown -h now")
    else:
        print("unsupported operating system.")

if __name__ == "__main__":
    confirm=input("Are you sure that you want to shutdown your computer?(yes/no):")

    if confirm.lower()=="yes":
        shutdown()
    else:
        print("shutdown cancelled.")
