import re
from urllib.parse import urlparse
def n(u):
    u=u.strip(); p=urlparse(u if '://' in u else 'https://'+u)
    h=p.netloc.lower().removeprefix('www.')
    return (h+p.path.rstrip('/')).lower()
