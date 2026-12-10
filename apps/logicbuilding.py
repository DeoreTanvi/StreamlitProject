# mylist=[5,3,9,2,8]
# max=min=mylist[0]
# for i in range(len(mylist)):
#     if mylist[i]>max:
#         max=mylist[i]
#     if mylist[i]<min:
#         min=mylist[i]

# print("Max-", max)
# print("Min-", min)

# intersection 
# arr1=[1,2,2]
# arr2=[2,2]
# result=[]
# for i in range(len(arr1)):
#     for j in range(len(arr2)):
#         if arr1[i]==arr2[j] and arr1[i] not in result:
#             result.append(arr1[i])
# print("Common element=", result)

# #rotation of array 
# arr=[1,2,3,4,5]
# newarr=[]
# for i in range(:-2)

#majority element in array
# arr = [3, 3, 4, 2, 4, 4, 2, 4, 4]
# majority = None

# for i in range(len(arr)):
#     count = 0
#     for j in range(len(arr)):
#         if arr[i] == arr[j]:
#             count += 1
#     if count > len(arr) // 2:
#         majority = arr[i]
#         break
# print("Majority element:", majority)  


#move zero to the end
# arr=[0,1,0,3,12]

# for i in arr:
#     if i==0:
#         arr.remove(i)
#         arr.append(i)

# print(arr)

#Dutch National Flag problem 


#intersection of three arrays

# arr1=[1,2,2]
# arr2=[2,2]
# arr3=[3,2]
# for i in arr1:
#     if i in arr2 and i in arr3:
#         print(i)

#Spiral Matrix


#Maximum consecutive ones
# arr=[1,1,0,1,1,1,1,0,0,1,1]
# count=0

# for i in range(len(arr)):
#     if i==1:
#         count+=1
# print(count)

#check for palindrome
# A=[1,2,3,2,1]
# if A==A[::-1]:
#     print("Palindrome")
# else:
#     print("Not a palindrome")

#merege two sorted lists
# arr1=[1,2,3,4]
# arr2=[4,3,5,6]
# new_arr=arr1+arr2
# new_arr.sort()
# print(new_arr)

#Count occurrence of number 
# arr=[2,2,1,4,5,3]
# count=0
# key=int(input("Enter key:"))
# for i in range(len(arr)):
#     if arr[i]==key:
#         count+=1
# print(count)

# string="programming"
# new_string=""
# for i in string:
#     if i not in new_string:
#         new_string+=i
# print(new_string)  


#count substring in a string 
# string=input("Enter string ")
# substring=input("Enter substring")
# count=0
# for i in range (len(string)):
#     if substring == string[i]:
#         count+=1
# print(count)







    
        


