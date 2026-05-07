import os as o
from time import sleep as s
if("data_dodo_task.txt" not in o.listdir()):
 o.system("touch data_dodo_task.txt")

def add_task():
  with open("data_dodo_task.txt","a") as f:
   task=input("enter task :")
   f.write(task+"\n")

def all_remove():
 try:
  with open("data_dodo_task.txt",'w') as f:
   f.write()
 except:
  print("remove sucsseful")
def remove():
 print('''1.remove
2.all remove''')
 x=input("what you what :")
 if(x=="1"):
  try:
   with open("data_dodo_task.txt","r") as file:
    tasks=file.readlines()
   for i,task in enumerate(tasks,start=1):
    print(f"{i}. {task.strip()}")
   num=int(input("enter task you whant delet (number):"))
   tasks.pop(num-1)
   with open("data_dodo_task.txt","w") as f:
    f.writelines(tasks)
  except:
   print("not task have in list") 
 elif(x=="2"):
  all_remove()
 else:
  print("only from this")
def see():
    with open("data_dodo_task.txt","r") as f:
     list_data=f.readlines()
    for i, task in enumerate(list_data,start=1):
     print(f"{i}.{task}")


while True:
 print('''1.add task
2.remove
3.see task
4.exit''')
 c_i=input("enter :")
 if(c_i=="1"):
  add_task()
 elif(c_i=="2"):
  remove()
 elif(c_i=="3"):
  see()
 elif(c_i=="4"):
  break
 else:
  print("chose in this number :")
