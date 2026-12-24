import re,unicodedata
def st(s):
    return ''.join(c if len(c)==1 else c[0] for c in (unicodedata.normalize('NFD',ch)[0] if ord(ch)>127 else ch for ch in s)).lower()
ORDS='primer[ao]?|segund[ao]|tercer[ao]?|[qc]uart[ao]|quint[ao]|se[xs]t[ao]|se[pt]*im[ao]|octav[ao]|noven[ao]|non[ao]|decim[ao]|ultim[ao]'
CR=re.compile(r'cru[zcs]ad[ao]s?')
JO=re.compile(rf'(?:{ORDS})\W{{1,3}}(?:y \w+ )?(?:jornada|iornada|pa[sf]*a[gj]e|expedicion|[ef]xpedicion|guerra [sf]a|viage|viaje|pa[sf]*age)')
TS=re.compile(r'tierra[ -]*[sf]an[tc]*a|ultramar|h?ieru[sf]al|jeru[sf]al|palestina')
RE=re.compile(r're ?- ?conqui[sf]ta')
NU=re.compile(rf'(?:{ORDS}|\b[1-9] ?[.ªºa]{{0,3}}|\b[ivx]{{1,4}}[.ªa]{{0,2}})\W{{0,4}}(?:y \w+ )?(?:gran )?cru[zcs]ad|cru[zcs]ada\W{{0,3}}(?:{ORDS}|[ivx]+\b)|(?:tres|cuatro|quatro|cinco|seis|siete|ocho|nueve|diez|once|doce|[4-9]) (?:\w+ )?cru[zcs]adas')
