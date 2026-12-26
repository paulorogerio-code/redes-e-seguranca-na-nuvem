logs=[('18:20','192.168.0.42'),('18:21','192.168.0.17'),('18:22','192.168.0.42')]
from collections import Counter
print('IP suspeito:',Counter(ip for _,ip in logs).most_common(1)[0][0])
