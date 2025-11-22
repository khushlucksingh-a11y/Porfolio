file = open("file.txt" , "r")
data = file.read()
print(data)
file.close()

file = open("file.txt" , "w")
file.write("Next Toppers is a New Delhi-based edtech platform founded in 2023 by educators Digraj Singh Rajput, Shobhit Nirwan, and Prashant Kirad, offering CBSE-aligned live and recorded classes, test series, and personalized learning tools for students in grades 9–12.&#x20;\n")
file.close()'''

'''file = open("file.txt" , "a")
file.write("""The registered office address for Next Toppers is:
Educrypt Edu Solutions Pvt. Ltd.
4824-G, No. 13, Balbir Nagar Extension
Shahdara, East Delhi
Delhi – 110032
India""")
file.close()

file = open("file.txt", "r")
data = file.readlines ()
for i in data:
    if i[0] == "T":
        print(i)
    else:
        print("Not feasible")
print(data)
file.close()