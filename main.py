import os

LINE = "import hmac,base64,time;print('%06d'%((lambda d:(int.from_bytes(d[(o:=d[-1]&15):o+4],'big')&0x7fffffff)%10**6)(hmac.digest(base64.b32decode(input(),True),(int(time.time())//30).to_bytes(8,'big'),'sha1'))))"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
