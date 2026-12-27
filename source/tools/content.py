# The Holloway
# Copyright (C) 2026 Ilúvatar
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

import json, pathlib, re
from PIL import Image, ImageOps
D = pathlib.Path(__file__).resolve().parent.parent; G = D / "game"; pair = {}
for l in (D / "work/ww1_tags.tsv").read_text().splitlines(): a, b, c = l.split("\t"); pair[a] = (b, int(c))
R = dict(GER=("wilhelm_ii", "Wilhelm II", 1888), AUH=("franz_joseph", "Franz Joseph I", 1848), OTT=("mehmed_v", "Mehmed V", 1909), RUS=("nicholas_ii", "Nicholas II", 1894), GBR=("george_v", "George V", 1910), FRA=("poincare", "Raymond Poincaré", 1913), ITA=("victor_emmanuel_iii", "Victor Emmanuel III", 1900), JAP=("taisho", "Emperor Taishō", 1912), USA=("wilson", "Woodrow Wilson", 1913), CHI=("yuan_shikai", "Yuan Shikai", 1912), ROM=("carol_i", "Carol I", 1881), BUL=("ferdinand_bulgaria", "Ferdinand I", 1887), SER=("peter_i_serbia", "Peter I", 1903), BEL=("albert_i", "Albert I", 1909), MON=("bogd_khan", "Bogd Khan", 1911), TIB=("dalai_13", "13th Dalai Lama", 1895), YUN=("tang_jiyao", "Tang Jiyao", 1913), GXC=("lu_rongting", "Lu Rongting", 1912), SHX=("yan_xishan", "Yan Xishan", 1911), XIN=("yang_zengxin", "Yang Zengxin", 1912))
out = []; from PIL import ImageDraw; RU = json.load(open(D / "work/rulers.json")); emblem = Image.new("RGB", (88, 100), (34, 42, 50)); q = ImageDraw.Draw(emblem); q.ellipse([22, 24, 66, 68], outline=(196, 164, 104), width=3); q.polygon([(44, 32), (56, 58), (32, 58)], fill=(196, 164, 104)); plain = []
for t in pair:
    img, name, y = R[t] if t in R else (t.lower(), *RU.get(t, ["Ruler of " + t[2:].title(), 1900])); src = next((D / "data/assets/portraits").glob(img + ".*"), None) if t in R else next((D / "data/assets/rulers").glob(img + ".*"), None)
    if src: pic = ImageOps.fit(Image.open(src).convert("RGB"), (88, 100), Image.LANCZOS, centering=(.5, .15))
    else:
        b = pair[t][0]; fl = next((p for k in (b, b.split("_")[0]) for p in [G / f"game/flagsH/{k}.png", G / f"game/flags/{k}.png"] if p.exists()), None); pic = Image.new("RGB", (88, 100), (24, 32, 42)); plain.append(name)
        if fl: q = Image.open(fl).convert("RGB"); q = q.resize((80, max(1, round(80 * q.height / q.width))), Image.LANCZOS); pic.paste(q, (4, (100 - q.height) // 2))
    pic.save(G / f"game/leadersIMG/ww1_{img}.png"); out.append(f"ww1_{img}\t{name}\tww1_{img}.png\t1914\t{pair[t][0]}")
for img, name, b in (("kerensky", "Alexander Kerensky", "rus"), ("lenin", "Vladimir Lenin", "comr"), ("lenin", "Vladimir Lenin", "rus_c"), ("ebert", "Friedrich Ebert", "ger"), ("ataturk", "Mustafa Kemal Atatürk", "tur_p"), ("ataturk", "Mustafa Kemal Atatürk", "tur"), ("charles", "Charles I", "auhu_m#19161121"), ("renner", "Karl Renner", "raus"), ("mehmed_vi", "Mehmed VI", "tur_m#19180704"), ("carranza", "Venustiano Carranza", pair["MEX"][0] + "#19140815"), ("obregon", "Álvaro Obregón", pair["MEX"][0] + "#19201201"), ("wied", "Wilhelm of Wied", pair["ALB"][0] + "#19140307"), ("zog", "Regency Council", pair["ALB"][0] + "#19200130"), ("abdulmejid", "Mustafa Kemal Atatürk", pair["OTT"][0] + "#19231029"), ("hussein_kamel", "Hussein Kamel", pair["EGY"][0] + "#19141219"), ("fuad", "Fuad I", pair["EGY"][0] + "#19171009"), ("harding", "Warren G. Harding", pair["USA"][0] + "#19210304"), ("coolidge", "Calvin Coolidge", pair["USA"][0] + "#19230802"), ("deschanel", "Paul Deschanel", pair["FRA"][0] + "#19200218"), ("millerand", "Alexandre Millerand", pair["FRA"][0] + "#19200923"), ("ferdinand_romania", "Ferdinand I", pair["ROM"][0] + "#19141010"), ("alexander_greece", "Alexander", pair["GRE"][0] + "#19170611"), ("constantine_i_greece", "Constantine I", pair["GRE"][0] + "#19201219"), ("george_ii_greece", "George II", pair["GRE"][0] + "#19220927"), ("boris", "Boris III", pair["BUL"][0] + "#19181003"), ("alexander_serbia", "Alexander I", pair["SER"][0] + "#19210816"), ("li_yuanhong", "Li Yuanhong", pair["CHI"][0] + "#19160607"), ("feng_guozhang", "Feng Guozhang", pair["CHI"][0] + "#19170806"), ("xu_shichang", "Xu Shichang", pair["CHI"][0] + "#19181010"), ("li_yuanhong2", "Li Yuanhong", pair["CHI"][0] + "#19220611"), ("cao_kun", "Cao Kun", pair["CHI"][0] + "#19231010"), ("amanullah", "Amanullah Khan", pair["AFG"][0] + "#19190228"), ("zewditu", "Zewditu", pair["ETH"][0] + "#19160927"), ("fisher", "Andrew Fisher", pair["AST"][0] + "#19140917"), ("hughes", "Billy Hughes", pair["AST"][0] + "#19151027"), ("bruce", "Stanley Bruce", pair["AST"][0] + "#19230209"), ("meighen", "Arthur Meighen", pair["CAN"][0] + "#19200710"), ("king_canada", "William Lyon Mackenzie King", pair["CAN"][0] + "#19211229")):
    src = next((D / "data/assets/portraits").glob(img + ".*"), None)
    if src: ImageOps.fit(Image.open(src).convert("RGB"), (88, 100), Image.LANCZOS, centering=(.5, .15)).save(G / f"game/leadersIMG/ww1_{img}.png")
    else:
        fl = next((p for k in (b.split("#")[0], b.split("#")[0].split("_")[0]) for p in [G / f"game/flagsH/{k}.png", G / f"game/flags/{k}.png"] if p.exists()), None); pic = Image.new("RGB", (88, 100), (24, 32, 42))
        if fl: q = Image.open(fl).convert("RGB"); q = q.resize((80, max(1, round(80 * q.height / q.width))), Image.LANCZOS); pic.paste(q, (4, (100 - q.height) // 2))
        pic.save(G / f"game/leadersIMG/ww1_{img}.png")
    out.append(f"ww1_{img}_{b.replace('#', '_')}\t{name}\tww1_{img}.png\t1914\t{b}")
print("plain emblem for", plain)
(D / "work/leaders.tsv").write_text("\n".join(out), "utf-8")
idx = (D / "work/leaders_index_original").read_text().rstrip(";\n"); (G / "game/leaders/Age_of_Civilizations").write_text(idx + ";" + "".join(o.split("\t")[0] + ";" for o in out))
s = (D / "work/Ages_original.json").read_bytes().decode("utf-8"); i = s.index("AgeOfTrenches"); a, b = s[:i], s[i:]; b = b.replace("AGE_EndYear: 1915", "AGE_EndYear: 1918", 1).replace("AGE_BeginningYear: 1916", "AGE_BeginningYear: 1919", 1); k = b.index("AgeofConflict"); w1 = b[:k]
for x, v in (("EXPENSES_ADMINSTRATION_MODIFIER: 4.05", "EXPENSES_ADMINSTRATION_MODIFIER: 3.6"), ("EXPENSES_ADMINSTRATION_DISTANCE: 3.15", "EXPENSES_ADMINSTRATION_DISTANCE: 1.9"), ("EXPENSES_MILITARY_UPKEEP_MODIFIER: 2.825", "EXPENSES_MILITARY_UPKEEP_MODIFIER: 1.9"), ("BASE_MOVEMENT_POINTS: 12", "BASE_MOVEMENT_POINTS: 20")): assert w1.count(x) == 1, x; w1 = w1.replace(x, v)
b = w1 + b[k:]; assert "1918" in b and "1919" in b; (G / "game/Ages.json").write_bytes((a + b).encode("utf-8"))
m = [x for x in (D / "work/music_original").read_bytes().decode("utf-8", "replace").strip().split(";") if x]; real = {p.name for p in (G / "music").iterdir()}; first = ["God_Save_the_King.mp3", "The_British_Grenadiers.mp3", "Farewell_of_Slavianka.mp3", "Rule_Britannia!.mp3", "over_there.mp3", "Battotai.mp3", "March.mp3", "Impact_Allegretto.ogg"]
lst = [x for x in first if x in real] + [x for x in m if x in real and x not in first]; (G / "music/Age_of_Civilizations").write_text(";".join(lst) + ";", "utf-8"); print("leaders", len(out), "| songs", len(lst), "| listed but missing", [x for x in m if x not in real], "| never listed", sorted(real - set(m) - {"Age_of_Civilizations"})[:8])
I = dict(
 GER=("A Place in the Sun", "Your industry has overtaken Britain's, your army is the best drilled in Europe, and your diplomats have left you with one dependable friend. France waits in the west and Russia grows stronger in the east every year."),
 AUH=("Eleven Peoples, One Crown", "Franz Joseph has reigned since 1848. His empire holds together through habit, railways and the army. Serbia's victories in the Balkans have made your own South Slavs restless."),
 GBR=("The Weary Titan", "The fleet rules the seas and the City of London finances the world. At home, Ireland is close to civil war over Home Rule. In Europe you have friends, but no promise to fight for them, except one old treaty about Belgium."),
 FRA=("Eyes on the Vosges", "Alsace and Lorraine were lost in 1871, and every schoolroom map still shows them in mourning. Your alliance with Russia is the one thing Berlin fears."),
 RUS=("The Giant Wakes", "Factories, railways and strikes are all growing at once. The army will be formidable by 1917, if there is peace until then. The Tsar still believes the villages love him."),
 OTT=("The Empire After the Balkans", "You have lost almost all of Europe in two years. The Committee of Union and Progress now rules in the Sultan's name, looking for money, warships and an ally."),
 ITA=("The Least of the Great Powers", "You are allied to Germany and Austria-Hungary, but the lands your patriots dream of belong to Austria. Libya has cost far more than anyone promised."),
 SER=("Victory and Exhaustion", "Two wars have doubled your territory and emptied your arsenals. In Belgrade, officers in a secret society are making plans that the government only half knows about."),
 BEL=("The Guaranteed Neutral", "Five powers have sworn to respect your neutrality. King Albert has read the German army's railway timetables and is not reassured."),
 JAP=("The New Reign", "The Meiji Emperor is gone and his son is unwell. Korea and Taiwan are yours, the treasury is in debt, and China's weakness tempts your generals."),
 USA=("Across the Ocean", "President Wilson has new laws for banks and trusts, and troubles with Mexico. Europe's quarrels seem very far away."),
 CHI=("The President and the Provinces", "Yuan Shikai has crushed the southern revolt and closed parliament. Beijing's orders are obeyed near Beijing. Further away, governors obey when it suits them. Tibet and Mongolia do not obey at all."),
 BUL=("The Robbed Victor", "You won the first Balkan war and lost everything in the second. Macedonia is Serbian, Dobruja is Romanian, and nobody in Sofia has forgiven it."),
 ROM=("Between Two Neighbours", "King Carol signed a secret alliance with Vienna that his ministers would never honour. Millions of Romanians live across the Carpathians."),
 GRE=("The King and the Minister", "Salonika is yours. King Constantine admires Germany, while his prime minister Venizelos trusts Britain."),
 NEJ=("The House of Saud", "You took al-Hasa from the Ottomans last year and rule Nejd on your own terms. The Rashidis of Hail are still your rivals."),
 HAI=("The Rashidis of Hail", "Your family once ruled Riyadh. Ottoman rifles keep you strong, and family murders keep you weak."),
 HEJ=("Guardian of the Holy Cities", "Sharif Hussein holds Mecca under the Sultan, watches the new railway with suspicion, and has a son asking quiet questions in Cairo."),
 YUN=("The Mountain Army", "Yunnan has one of the best trained armies in China, and it lies a very long way from Beijing. Tang Jiyao means to keep it so."),
 GXC=("The Old Bandit's Province", "Lu Rongting rose from outlaw to governor. He is loyal to Yuan Shikai for exactly as long as it pays."),
 SHX=("Yan Xishan's Walls", "You survived the revolution by bending. Mountains surround your province, and you intend to stay behind them."),
 XIN=("The Far West", "Yang Zengxin rules alone from Urumqi, beyond any help from Beijing, with Russia at the door."),
 TIB=("The Thirteenth Returns", "The Dalai Lama has driven out the Chinese garrison and declared that Tibet rules itself. At Simla, British, Chinese and Tibetan envoys are arguing over a border."),
 MON=("The Holy Khan", "Mongolia broke from the Qing in 1911 under the Bogd Khan. Russia protects you, for its own reasons."),
 IND=("The Raj", "A few thousand British officials govern three hundred million people. Congress still asks politely."),
 PER=("The Divided Kingdom", "The Shah is sixteen. Russian troops sit in your north, the British guard the oil in your south, and the treasury is empty."),
 EGY=("The Veiled Protectorate", "The Khedive reigns, the Sultan is sovereign on paper, and the British consul decides."),
 ETH=("The Uncrowned Heir", "Menelik II died in December. His young grandson Iyasu rules without a crown, and the nobles are counting his mistakes."),
 MEX=("The Usurper", "General Huerta took power through murder. Villa, Zapata and Carranza are all marching against him."),
 SPA=("After the Empire", "The colonies went in 1898. What remains is a costly war in Morocco and a quarrelling parliament."))
json.dump({t: dict(title=a, text=b) for t, (a, b) in I.items() if t in pair}, open(D / "work/intros.json", "w"), ensure_ascii=False)
