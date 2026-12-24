# """
# Q)find duuplicate ips in
# ips = [
#     "192.168.1.1",
#     "192.168.1.2",
#     "192.168.1.1",
#     "10.0.0.1",
#     "192.168.1.2"
# ]
# A) 192.168.1.1
# 192.168.1.2

# """

from collections import Counter
def duplicate(list_of_ips):
    out = []
    for each, count in Counter(list_of_ips).items():
        if count > 1:
            out.append(each)
    return out

print(duplicate([
    "192.168.1.1",
    "192.168.1.2",
    "192.168.1.1",
    "10.0.0.1",
    "192.168.1.2"
]))
