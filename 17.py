def Average(arr):
    temp = 0
    count = 0
    for x in arr:
        temp+=x; count+=1
    return temp/count
#
# def Sum(arr):
#     temp = 0
#     arr = str(arr)
#
#     for y in arr:
#         if y!="-":
#             temp+=int(y)
#     return temp
#
#
#
# f = open("17-272.txt")
# arr = []
# arrtemp = []
# temp = []
# count  = 0
# for x in map(int, f.readlines()):
#     arr.append(x)
# for x in range(len(arr) - 1):
#     if max(arr[x:x+2]) > Average(arr):
#         count+=1
#         arrtemp+=arr[x:x+2]
# print(arrtemp)
#
# for x in arrtemp:
#     temp.append(Sum(x))
# print(max(temp))

#
# def F(arr, av):
#     for x in arr:
#         if x > av:
#             return False
#     return True
#
#
# def SumLast(arr):
#     temp = 0
#     for x in arr:
#         temp+= int(str(x)[-1:])
#     if temp == 7: return True
#
#     return False
# print("qw21331313e"[-1:])
#
# count = 0
# f = open("17-271.txt")
# arr = []
# temp = []
# m = []
# for x in map(int,f.readlines()):
#     arr.append(x)
# for x in range(len(arr) - 1):
#     if SumLast(arr[x:x+2]):
#         count+=1
#         temp.append(arr[x:x+2])
# av = Average(arr)
# for x in temp:
#     if F(x, av):
#         m.append(sum(x))
# print(count, max(m))

# def SumNum(n):
#     temp = 0
#     for x in str(n):
#         temp+=int(x)
#     return temp
#
# def D35(arr):
#     temp = 0
#     for x in arr:
#         if x%35 == 0:
#             temp+=SumNum(x)
#     return temp
#
# def F(arr,allarr):
#     temp = D35(allarr)
#     if ((arr[0] > temp and hex(arr[1])[-2:] == "ef") or (arr[1] > temp and hex(arr[0])[-2:] == "ef")) and (not(arr[0] > temp and arr[1] > temp)):
#         return True
#     return False
#
# count = 0
# f = open("17-243.txt")
# arr = []
# temp = []
# c = []
# for x in map(int, f.readlines()):
#     arr.append(x)
# for x in range(len(arr) - 1):
#     if F(arr[x:x+2], arr):
#         count+=1
#         temp.append(arr[x:x+2])
# for x in temp:
#     c.append(sum(x))
# print(count, min(c))
#
#
# def SumNum(n):
#     temp = 0
#     for x in str(n):
#         temp+=int(x)
#     return temp
#
# def D35(arr):
#     temp = 0
#     for x in arr:
#         if x%61 == 0:
#             temp+=SumNum(x)
#     return temp
#
# def F(arr,allarr):
#     temp = D35(allarr)
#     if ((arr[0] > temp and str(arr[1])[-2:] == "33") or (arr[1] > temp and str(arr[0])[-2:] == "33")) and (not(arr[0] > temp and arr[1] > temp)):
#         return True
#     return False
# arr = []
# temp = []
# c = []
# count = 0
# f = open("17-243.txt")
# for x in map(int, f.readlines()):
#     arr.append(x)
# for x in range(len(arr) - 1):
#     if F(arr[x:x+2], arr):
#         count+=1
#         temp.append(arr[x:x+2])
# for x in temp:
#     c.append(sum(x))

# print(count, min(c))

# def Test(arr,av):
#     temp = 0
#     te = 0
#     for x in arr:
#         if str(x)[-1:] == "8": temp+=1
#     for x in arr:
#         if x < av: te += 1
#     if temp >1 and te > 1: return True
#     return False
# arr = []
# temp = []
# t = []
# count = 0
# f = open("17-1.txt")
# for x in map(int, f.readlines()):
#     arr.append(x)
# for x in range(len(arr) - 2):
#     if Test(arr[x:x+3],Average(arr)):
#         count+=1
#         temp.append(arr[x:x+3])
# for x in temp:
#     t.append(sum(x))
# print(count, max(t))
#
# def Count(arr):
#     for x in arr:
#         if bin(x)[2:].count("1") != 3: return False
#     return True
#
# count = 0
# f = open("17-6.txt")
# arr = []
# temp = []
# for x in map(int, f.readlines()):
#     arr.append(x)
# for x in range(len(arr)-1):
#     if Count(arr[x:x+3]):
#         count+=1
#         temp.append(max(arr[x:x+3]))
# print(count,sum(temp))

# def Test(x):
#
#     if hex(x)[-1:] == "9" and hex(x)[-2:]!="A9": return True
#     return False
#
# f = open("17-7.txt")
# arr = []
# temp = []
# for x in map(int,f.readlines()):
#     arr.append(x)
# for x in arr:
#     if Test(x): temp.append(x)
# print(len(temp),max(temp))

def Test(arr):
    if (len(str(arr[1])) == 3 and arr[1] > 0 and str(arr[1])[-1:] == "5") and ((len(str(arr[0])) != 3 or arr[0] <= 0 or str(arr[0])[-1:] != "5")) and (len(str(arr[2])) != 3 or arr[2] <= 0 or str(arr[2])[-1:] != "5"):
        return True
    return False


f = open("17-202.txt")
count = 0
arr = []
temp = []
c = []
for x in map(int, f.readlines()):
    arr.append(x)
for x in range(len(arr) - 2):
    if Test(arr[x:x+3]):
        temp.append(arr[x:x+3])
        count += 1
for x in temp:
    c.append(sum(x))
print(count, max(c))