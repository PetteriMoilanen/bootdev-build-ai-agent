from functions.get_files_info import get_files_info

print("Result for current directory:")
print(get_files_info("calculator", "."))

for dir in ["pkg", "/bin", "../"]:
    print(get_files_info("calculator", dir))

#print(get_files_info("calculator", "../"))
#print(get_files_info("calculator", "main.py"))
