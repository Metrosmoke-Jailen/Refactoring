# by Kami Bigdely
# Remove control flag
# Reference: https://searchcode.com/file/92870153/frameworkconsole/framework.py/

def backdoor_srcmethod():
    while True:
        print(
            "Puts the Android Agent inside an Android App APK. "
            "The application runs normally, with extra functionality."
        )

        input_file = input("APK to Backdoor: ").strip()

        if not input_file:
            return

        print("Doing other stuff.")

if __name__ == "__main__":
    backdoor_srcmethod()
