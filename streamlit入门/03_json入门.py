# 作者：XJL
# 2026年12月26日21时59分10
import json
#写入json文件
user ={
        "name":"XJL",
        "age":18,
        "gender":"男",
        "email":"xjl@example.com",
        "phone":"13800000000",
}

with open('resource/user.json','w',encoding='utf-8') as f:
        #ensure_ascii=False: 不使用转义字符，直接写入中文
        #indent=2: 缩进2个空格
        json.dump(user,f,ensure_ascii=False,indent=2)

#读取json文件
with open('resource/user.json','r',encoding='utf-8') as f:
        user = json.load(f)
        print(user)
