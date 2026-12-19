# tổng các chữ số của một số
def tong_chuso(n):
    if n<10:
        return n
    else:
        return n%10+tong_chuso(n//10)
n=int(input())
print(tong_chuso(n))

# tính lũy thừa a^b
def tinh_luy_thua(a,b):
    if b==1:
        return a
    else:
        return a*tinh_luy_thua(a,b-1)
a,b=map(int,input().split())
print(tinh_luy_thua(a,b))

# kiểm tra chuỗi đối xứng
def doi_xung(str):
    if len(str)<=1:
        return True
    elif str[0]!=str[-1]:
        return False
#đây là hai điều kiện cơ sở đề nhánh tiếp theo chạy về
    else:
        return doi_xung(str[1:-1])
s=str(input())
print(doi_xung(s))

# tìm kiếm nhị phân bằng đệ quy
def tim_kiem(n:int,lst:list,trai,phai):
    mid=(trai+phai)//2
    if trai>phai:
        return -1
    elif lst[mid]>7:
        return tim_kiem(n,lst,trai,mid-1)
    else:
        return tim_kiem(n,lst,mid+1,phai)
    


n=int(input())
lst=list(map(int,input().split()))
print(tim_kiem(n,lst,0,len(lst)-1))

# đếm số cách leo cầu thang
def so_buoc(n):
    if n==1:
        return 1
    elif n==2:
        return 2
    else:
        return so_buoc(n-1)+so_buoc(n-2)
n=int(input())
print(so_buoc(n))
    

# trả về số đảo ngược
def dem_chu_so(n):
    if n<10:
        return 1
    else: 
        return 1+ dem_chu_so(n//10)
def dao_nguoc(n):
    if n<10:
        return n
    else:
        a=n%10
        return a*(10**(dem_chu_so(n)-1))+dao_nguoc(n//10)
n=int(input())
print(dao_nguoc(n))

# in ngược chuỗi
def dao_nguoc_chuoi(s):
       if len(s)==1:
           return s
       else:
            return s[-1]+dao_nguoc_chuoi(s[:-1])
s=str(input().strip())
print(dao_nguoc_chuoi(s))
          
# bài toán tháp Hà Nội
buoc=0
def thap_ha_noi(n,cotnguon,trunggian,cotdich):#đang có n đĩa ở cột A
    global buoc
    if n==1:
        buoc=buoc+1
        print('bước {}:chuyển {} đĩa từ  {} sang  {}'.format(buoc,n,cotnguon,cotdich))
        return
    
        
    thap_ha_noi(n-1,cotnguon,cotdich,trunggian)#lúc này cột trung gian thành cột đích ,tức là đích đến của đĩa bây giờ phải là cột trung gian
    buoc=buoc+1
    print('bước {}:chuyển {} từ {} sang {} '.format(buoc,n,cotnguon,cotdich))#chuyển đĩa nhỏ hơn từ cột nguồn sang để tạm bên cột trung gian
    thap_ha_noi(n-1,trunggian,cotnguon,cotdich)#bây giờ ta cần lấy đĩa từ cột trung gian để chuyển sang cột đích
n=int(input())
thap_ha_noi(n,'A','B','C')
print('______________')






    

    




