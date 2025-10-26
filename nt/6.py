import json

def fun(name,data):
    
   
    with open(f"{name}.json",mode="w",encoding="utf-8") as file:
        json.dump(data,file,ensure_ascii=True,indent=4)

ds={
        'usernaem':input('usernameni kirit:'),
        'email':input('emailni kirit:'),
        'age':input('age ni kirit:'),
        'phone':input('telni kirit:')
    }
     

fun('fayl',ds)


