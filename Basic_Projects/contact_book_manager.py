dis={}

file_name=r"C:\Users\INOOOOOOO\OneDrive\Desktop\random_file\for_py_project\phone_number.txt"

try:
    with open(file_name) as file:
        for line in file:
            c=line.strip()
            if ':' in c:
                name,number=c.split(":")
                name_save=name.strip()
                number_save=number.strip()
                dis[name_save]=number_save
except FileNotFoundError as fi:
    print(f"file not found\n{fi}")

def search_con():
    input_name=input("enter a name you contak list:")
    if input_name in dis:
        con=dis[input_name]
        return f"name={input_name}:number={dis[input_name]}"
    else:
        return f"{input_name} not found.."
def all_con():
    for i in dis:
        print(f"{i}:{dis[i]},")
        
    
def add_new():
    name_input=input("enter a name you save:")
    namber_input=input("enter number add in your concat list:")
    dis[name_input]=namber_input
    try:
        with open(file_name,'a') as f:
            f.write(f"\n{name_input}:{namber_input}")
    except FileNotFoundError as fi:
        print(f"file not found\n{fi}")
    return f"add in your list\n{name_input}:{namber_input}"

print("---------------------------------------------------------------------")
print("\t\t-----wellcome to your contah list-----")
print("---------------------------------------------------------------------")
try:
    while True:
        print("1.search\n2.all show\n3.addd new\n4.exit")
        choose_1=input("enter number you choose:")
        print("---------------------------------------------------------------------")
        if choose_1=='1':
            print(search_con())
            print("---------------------------------------------------------------------")
        elif choose_1=='2':
            all_con()
            print("---------------------------------------------------------------------")
        elif choose_1=='3':
            print(add_new())
            print("---------------------------------------------------------------------")
        elif choose_1=='4':
            print("good by")
            print("---------------------------------------------------------------------")
            break
        else:
            print("wrong number choose")
            print("---------------------------------------------------------------------")
except:
    pass
print("---------------------------------------------------------------------")
