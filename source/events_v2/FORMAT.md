# More events for the 1914 scenario (second round)
One JSON file per region: a list of objects.

{"id":"tr_nusret","date":"1915-03-08","who":"OTT","title":"max 45 characters","text":"1 to 3 sentences, 90 to 300 characters","article":"exact English Wikipedia article title that mentions this event and its date","source":"author, title of a real book or article","disputed":null,
 "need":["war:OTT:GBR"], "after":[["other_event_id",0]],
 "choices":[{"label":"max 48 characters","real":true,"fx":{"stability":-0.03,"money":-60}},{"label":"...","real":false,"fx":{}}]}

Rules
- Dates 1914-01-01 to 1923-12-31, the real date. Only things that really happened. LOOK UP THE DATE: run  python3 verify.py yourfile.json  and fix or drop every event it flags, unless you confirmed the date elsewhere.
- `who` is the country that decides. Exactly one choice has real:true and it is what really happened. 1 to 3 choices; one choice is fine for things nobody decided.
- `need` (optional): war:A:B when it only makes sense during that war.
- `after` (optional): this event only comes if that earlier event ended with that choice (0 is the first choice). Use ids from existing.txt or your own file. BUILD CHAINS: preparation, landing or attack, battle, victory or defeat, consequence. About a third of your events should belong to a chain.
- fx keys: stability (-0.12 to 0.08), money (-250 to 250), prestige (-12 to 10), manpower (-80000 to 0, only for losses), opinion {"FRA":-20}.
- troops, only for real offensives, landings, mobilisations and civil wars, the way the WW2 scenario does it: every listed province gets the same small army, and ALL sides get some.
  "troops":[{"who":"GBR","at":[26.2,40.1],"n":4,"men":3000},{"who":"OTT","at":[26.5,40.2],"n":4,"men":3000}]
  at = longitude, latitude of the front. n = provinces, 2 to 12. men = soldiers in EACH province: 1000 to 3000 normally, up to 6500 only for the very largest offensives.
- "occupy":{"who":"GBR","from":"OTT","at":[26.2,40.05],"n":1} for a landing or a city that really fell. The troops of the same country in that choice are then placed there. n = 1 to 3.
- Do not mention effects in the text; the game shows them by itself.
- Some choices are simply good, some simply bad. Do not give every choice a cost.
- Write fresh, in plain, dry, humane English. No copied sentences, no quotations longer than a few words, no lyrics or poems, no modern slang, no exclamation marks, no dashes used as pauses.
- Show what really happened, with no side's propaganda. Name atrocities plainly, never celebrate them. If historians disagree, say so in "disputed" in one sentence.
- Never invent a source, a quotation or a number.
- Nothing that existing.txt already tells, also not under another title.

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
