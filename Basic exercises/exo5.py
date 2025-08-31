def student(nom, classs):
    for name in dir(nom):
        print(name)
    return (f"je m'appele {nom} et je fais {classs}")

print(student("kana", "license"))