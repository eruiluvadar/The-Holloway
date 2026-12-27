# New events for the 1914 scenario
One JSON file per region: a list of objects.

{"id":"de_spartacus_letters","date":"1916-01-27","who":"GER","title":"max 45 characters","text":"1 to 3 sentences, 90 to 300 characters","article":"exact English Wikipedia article title with a good free picture","source":"book or article, author and title","disputed":null,
 "choices":[{"label":"max 48 characters","real":true,"fx":{"stability":-0.03,"money":-60}},{"label":"...","real":false,"fx":{}}]}

- Dates 1914-01-01 to 1923-12-31, the real date (mid-month if only the month is known). Only things that really happened.
- `who` is the country that decides. Exactly one choice has real:true, and it must be what really happened. 2 choices, sometimes 3.
- fx keys: stability (-0.12 to 0.08), money (-250 to 250), prestige (-12 to 10), manpower (-80000 to 60000), opinion {"FRA":-20}. Nothing else. Some choices may be simply good and some simply bad. Do not give every choice a cost.
- Optional "need":["war:GER:FRA"] when the event only makes sense during that war. Use it for battles and wartime shortages.
- Mix: politics, economy good and bad, strikes, science, inventions, culture, sport, disasters, crime, daily life, colonies, ethnic minorities, women, press, and war at human scale. No more than a third about battles.
- Write every text fresh, in plain, dry, humane English. No copied sentences, no quotations longer than a few words, no song lyrics or poems, no modern slang, no exclamation marks, no dashes used as pauses.
- Show what really happened, with no side's propaganda. Name atrocities plainly and never celebrate them. If a fact is argued over by historians, say so in "disputed" in one sentence.
- Never invent a source, a quotation or a number. If unsure of an exact fact, check it or leave it out.
- Not already used: see existing.txt.

Country codes:
GER = Germany
AUH = Austria-Hungary
FRA = France
GBR = United Kingdom
RUS = Russia
OTT = Ottoman Empire
ITA = Italy
SER = Serbia
BEL = Belgium
JAP = Japan
USA = United States
CHI = Republic of China
BUL = Bulgaria
ROM = Romania
GRE = Greece
IND = British Raj
BRA = Brazil
CAN = Canada
NED = Netherlands
AST = Australia
POR = Portugal
PER = Persia
ARG = Argentina
SPA = Spain
MEX = Mexico
SWE = Sweden
PRU = Peru
ETH = Ethiopia
EGY = Egypt
SAF = South Africa
COL = Colombia
DEN = Denmark
NOR = Norway
VEN = Venezuela
FIN = Finland
BOL = Bolivia
MOR = Morocco
SIA = Siam
CHL = Chile
MON = Mongolia
NEJ = Nejd
AFG = Afghanistan
FEN = Fengtian Clique
SON = SON
TIB = Tibet
XIN = Xinjiang
HEJ = Hejaz
HAI = Jabal Shammar
NZL = New Zealand
PRY = Paraguay
NFL = Newfoundland
MYS = Mysore
SIC = Sichuan
YEM = Yemen
OMN = Muscat
SNU = Senussi Order
MAC = Ma Clique
ECU = Ecuador
TUN = Tunis
BUK = Bukhara
GAN = GAN
CAM = Cambodia
FMS = Federated Malay States
URY = Uruguay
CUB = Cuba
SWI = Switzerland
GXC = Guangxi Clique
YUN = Yunnan
NIC = Nicaragua
GTM = Guatemala
SOK = Sokoto
ALB = Albania
FEZ = FEZ
RAJ = Rajputana
GDC = Guangdong
SHX = Shanxi
SWK = Sarawak
HYD = Hyderabad
NPL = Nepal
HND = Honduras
HDR = Hadhramaut
LBR = Liberia
KSH = Kashmir
GZH = Guizhou
PAN = Panama
MNT = Montenegro
DOM = Dominican Republic
CRI = Costa Rica
OMI = Imamate of Oman
LUX = Luxembourg
KUW = Kuwait
LEB = Lebanon
DAR = Darfur
RWN = Rwanda
URU = Burundi
BTN = Bhutan
JOH = Johor
HTI = Haiti
SLV = El Salvador
DRV = Dervish State
QTR = Qatar
SWA = Swaziland
BHR = Bahrain
BUG = Buganda
TNG = Tonga
NIU = Niue
COK = Cook Islands
SKM = Sikkim
