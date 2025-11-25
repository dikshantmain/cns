# tiny_playfair.py -- small menu-driven Playfair cipher

def build(k):
    k = "".join(ch for ch in k.upper() if ch.isalpha()).replace("J","I")
    seen = []
    for ch in k + "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if ch not in seen: seen.append(ch)
    sq = [seen[i*5:(i+1)*5] for i in range(5)]
    pos = {c:(r,cidx) for r in range(5) for cidx,c in enumerate(sq[r])}
    return sq, pos

def prep_enc(s):
    s = "".join(ch for ch in s.upper() if ch.isalpha()).replace("J","I")
    out=[]; i=0
    while i < len(s):
        a=s[i]; b=(s[i+1] if i+1<len(s) else "")
        if b=="" or a==b:
            out.append(a+"X"); i+=1
        else:
            out.append(a+b); i+=2
    return out

def pairs(s): return [s[i:i+2] for i in range(0,len(s),2)]

def transform(text,sq,pos,mode):
    enc = (mode=="enc")
    if enc:
        digs = prep_enc(text)
    else:
        s="".join(ch for ch in text.upper() if ch.isalpha()).replace("J","I")
        if len(s)%2: return "Bad ciphertext length"
        digs = pairs(s)
    res=[]
    for a,b in digs:
        ra,ca=pos[a]; rb,cb=pos[b]
        if ra==rb:
            if enc: res.append(sq[ra][(ca+1)%5]+sq[rb][(cb+1)%5])
            else:   res.append(sq[ra][(ca-1)%5]+sq[rb][(cb-1)%5])
        elif ca==cb:
            if enc: res.append(sq[(ra+1)%5][ca]+sq[(rb+1)%5][cb])
            else:   res.append(sq[(ra-1)%5][ca]+sq[(rb-1)%5][cb])
        else:
            res.append(sq[ra][cb]+sq[rb][ca])
    return "".join(res)

def menu():
    sq,pos = build("PLAYFAIREXAMPLE")
    while True:
        print("\n1:Set key 2:Encrypt 3:Decrypt 4:Exit")
        c=input("Choice: ").strip()
        if c=="1":
            k=input("Key: "); sq,pos=build(k if k else "PLAYFAIREXAMPLE"); print("Key set.")
        elif c=="2":
            p=input("Plaintext: "); print("Ciphertext:", transform(p,sq,pos,"enc"))
        elif c=="3":
            ct=input("Ciphertext: "); print("Plaintext:", transform(ct,sq,pos,"dec"))
        elif c=="4":
            break
        else:
            print("Invalid")

if __name__=="__main__": menu()
