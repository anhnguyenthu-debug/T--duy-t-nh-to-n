# tìm hai số lớn nhất của một dãy
def lonnhat(lst):
    if len(lst)==2:
        return None
    else:
        max1=float('-inf')
        max2=float('-inf')
        for x in lst:
            if x>max1:
                max1=max2
                max2=x
            elif x>max2 and x!=max1:
                max2=x
    return max1,max2
lst=list(map(int,input().split()))
print(lonnhat(lst))
#tìm kiếm một số cho trước trong một list
def timkiem(lst,x,left,right):
    if left<=right:
        mid=(left+right)//2
        if lst[mid]==x:
            return mid
        elif lst[mid]<x:
            left =mid +1
            return timkiem(x,left,right)
        else:
            right=mid-1
            return timkiem(x,left,right)
    else:
        return -1
lst=list(map(int,input().split()))
x=int(input())
print(timkiem(lst,x,0,len(lst)-1))
#sắp xếp một mảng từ nhỏ đến lớn,sắp xếp nổi bọt
def sapxep(lst):
    for x in range(len(lst)):
        for y in range(0,len(lst)-x-1):#xét các phần tử ở trước lst[x]
            if lst[y]>lst[y+1]:#nếu số đứng trước nhỏ hơn số sau,đổi chỗ hai số
                lst[y],lst[y+1]=lst[y+1],lst[y]#đổi chỗ hai số
    return lst
lst=list(map(int,input().split()))
print(sapxep(lst))
# tìm chỉ số của một số cho trước trong một mảng chưa sắp xếp
def timkiem(x,lst):
    for i in range(0,len(lst)-1):
        if lst[i]==x:
            return i
lst=list(map(int,input().split()))
x=int(input())
print(timkiem(x,lst))

# sắp xếp chọn,từ bé đến lớn
def sapxepchon(danh_sach):
    lst=danh_sach.copy()#tạo một bản sao để khi xáo trộn không làm thay đổi danh sách gốc
    for i in range(0,len(lst)-1):#duyệt từ phần tử đầu tiên đến phần tử gần cuối
        nho_nhat=i#gán số nhỏ nhất là số ở vị trí
        for y in range(i+1,len(lst)):#duyệt các phần tử sau i để xem có phần tử nào bé hơn không
            if lst[y]<lst[i]:#nếu số ở y bé hơn
                nho_nhat=y#gán lại biến nhỏ nhất
        if lst[i]!=lst[nho_nhat]:#khi đã duyệt xong ,nếu nhỏ nhất đã thay dổi
            lst[i],lst[nho_nhat]=lst[nho_nhat],lst[i]#đổi chỗ hai số
    return lst
danh_sach=list(map(float,input().split()))
lst=sapxepchon(danh_sach)
print(lst)


# sắp xếp nhanh



            





    