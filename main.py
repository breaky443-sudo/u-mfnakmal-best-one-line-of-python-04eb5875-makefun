import os

LINE = "import hmac,base64,struct,hashlib,time;print(str((lambda d:(int.from_bytes(d[(d[-1]&15):(d[-1]&15)+4],'big')&0x7fffffff)%10**6)(hmac.new(base64.b32decode(input(),True),struct.pack('>Q',int(time.time())//30),hashlib.sha1).digest())).zfill(6))"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
