import re
str = "ahwhdgakdhakdva"
tar = "gak"

match = [match.start() for match in re.finditer(tar, str, re.IGNORECASE)]
print(match)