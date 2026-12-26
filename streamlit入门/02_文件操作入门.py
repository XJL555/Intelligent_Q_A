#读文件
    #打开
f = open("./resource/启程.txt" , "r" , encoding="utf-8")

    #读文件
content = f.read()
print(content)

    #关闭文件
f.close()

#写文件
    #打开
f = open("./resource/test.txt" , "w" , encoding="utf-8")
    #写入
f.write("静夜思\n")
f.write("1233\n")

f.close()


#释放资源，避免异常(最佳)自动关闭文件
with open("./resource/test.txt" , "w" , encoding="utf-8") as f:
    #写入
    f.write("静夜思\n")
    f.write("1233\n")