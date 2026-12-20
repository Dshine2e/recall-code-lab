# 서로 겹치지 않는 이름이 많을수록 가지가 많아진다: 한 글자 이름 16개와, 같은 글자를 쓰는 두 글자 이름 짝 2쌍
names = [chr(97 + i) for i in range(16)]
names += ["qr", "rq", "st", "ts"]
print(len(names))
print("\n".join(names))
