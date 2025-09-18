def salom():
    salom=int(input("son kirit"))
for i in range(1,4,1):
    print(salom())
#2
def teskari(text: str):
    return text[::-1]
matn=("jasminaka")
print(teskari(matn))
#3
def son():
        a=[1,2,3,4,5,6,7,8,9,8,7,66,5,4,3,3]
        kotasi=max(a)
        print (son(kotasi))
#4
def q():
    ism = input("Ismingizni kiriting: ")
    print(f"Salom, {ism}! Siz ismingizni kiritdingiz. Bobti, hayr!")
    
#5
def is_even(n):
    return n%2==0
s=int(input("Son kiriting:"))
print(is_even(s))
# 5.Son juft yoki toq ekanligini tekshiruvchi funksiya yozing (def is_even(n: int) -> bool).  