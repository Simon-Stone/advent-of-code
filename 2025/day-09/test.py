from itertools import groupby
from operator import itemgetter


data_seq = [2, 3, 4, 5, 12, 13, 14, 15, 16, 17]
for k, g in groupby(enumerate(data_seq), lambda x: x[0] - x[1]):
    print(list(map(itemgetter(1), g)))
