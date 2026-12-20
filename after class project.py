#student app accses maneger
camera=1
microphone=2
storage=4

#app list
allowed_apps=["coding app,math app,reading app,science app"]
restricted_apps=["gaiming app,shopping app,social media app"]

#get requested app
app=input("what app do you want to accses? ").lower()

print("\n--- identity opperator check ---")
student_age=11
if type(student_age) is int:
    print("The student age is stored as a number.")
elif type(student_age) is not str:
    print("The student age is not stored as text.")

print("\n--- Membership opperator check ---")
if app in allowed_apps:
    print("that app is approved,you can use it")
else:
    print("that app is not approved, you cannot use it")

print("\n--- App permissions settings")
student_permissions=2
print("permission bits:",
bin(student_permissions))
if student_permissions>0 and camera>0:
    print("camera permisssion:enabled")
