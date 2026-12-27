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

P = [("FRA","GER",1,"Paris Has Fallen","German boots are on the Champs-Élysées. The government has fled to Bordeaux, as it did in 1870.",["FRA:Vosges","FRA:Meurthe-et-Moselle","FRA:Meuse"]),
 ("BEL","GER",0,"Brussels Is Taken","The Germans have marched through Brussels. King Albert still holds a strip of flooded fields by the sea.",["BEL"]),
 ("SER","AUH",0,"Belgrade Is Lost","The army can surrender, or walk over the Albanian mountains in winter with its old king in an ox cart.",["SRB"]),
 ("RUS","GER",1,"Petrograd Occupied","The capital of the Tsars is in German hands, and the army has no one left to obey.",["LTU","LVA","POL"]),
 ("GER","FRA",1,"Berlin Has Fallen","French flags hang on the Unter den Linden. The generals want civilians to sign whatever comes next.",["FRA"]),
 ("GER","RUS",1,"The Russians in Berlin","Cossacks are watering their horses in the Spree.",["POL","RUS"]),
 ("GER","GBR",1,"The British in Berlin","The Kaiser's palace is a British headquarters, and the fleet waits in port for orders.",["TZA","NAM","CMR","TGO"]),
 ("AUH","RUS",1,"Vienna Under Occupation","Eleven peoples are asking eleven different questions about what happens now.",["UKR","POL"]),
 ("AUH","ITA",1,"Italians on the Ringstrasse","The old enemy from the Isonzo has reached Vienna.",["ITA","SVN"]),
 ("OTT","RUS",1,"The Cross on Hagia Sophia","Russia has the city it has wanted for centuries. The Sultan's ministers are on a boat to Asia.",["ARM","GEO"]),
 ("OTT","GBR",1,"The Fleet Off the Golden Horn","British guns are trained on the palace, and the Committee's leaders have vanished in the night.",["IRQ","ISR","PSX"]),
 ("ITA","AUH",1,"Rome Occupied","The government that chose this war is asking who voted for it.",["ITA:Veneto","ITA:Udine","ITA:Belluno","ITA:Treviso"]),
 ("ROM","GER",0,"Bucharest Is Lost","The court has moved to Iași. Half the country is gone, but the army in Moldavia still stands.",["ROU:Constanta","ROU:Tulcea"]),
 ("BUL","SER",1,"Sofia Has Fallen","The third war in six years has ended in your own capital.",["MKD"]),
 ("GRE","BUL",1,"Athens Has Fallen","King and minister blame each other from separate ships.",["GRC:Kentriki Makedonia","GRC:Anatoliki Makedonia kai Thraki"]),
 ("MNT","AUH",1,"Cetinje Surrenders","Mount Lovćen is taken. King Nicholas has left for Italy.",["MNE"]),
 ("GBR","GER",1,"London Occupied","No enemy has done this since 1066. The King is on his way to Canada.",["KEN","GHA","NGA"]),
 ("CHI","JAP",0,"Beijing Occupied","The capital is lost, but China has never been only its capital.",["CHN:Shandong"]),
 ("JAP","CHI",1,"Tokyo in Foreign Hands","It was not supposed to be possible.",["TWN"]),
 ("MEX","SON",1,"The North Rides into Mexico City","Villa and Zapata take turns sitting in the presidential chair for the photographers.",["MEX"]),
 ("SON","MEX",1,"The Revolution Is Crushed","Federal troops hold the northern railways, and Carranza has crossed the border.",["MEX"]),
 ("HAI","NEJ",1,"Hail Opens Its Gates","The Rashidi emirs have run out of heirs and allies.",["SAU"]),
 ("NEJ","HAI",1,"Riyadh Is Lost Again","The House of Saud has lived in exile before.",["SAU"]),
 ("HEJ","OTT",1,"Mecca Retaken","The Sultan's soldiers are back in the holy city, and the Sharif's sons are in the desert.",["SAU"]),
 ("YUN","CHI",1,"Kunming Falls","Beijing has finally reached the mountains of the south-west.",["CHN"])]
def ch(label, real, **fx): return dict(label=label, result="", historical=bool(real), effects=fx)
def build(live):
    out = []
    for l, w, real, title, text, land in P:
        if l not in live or w not in live: continue
        i = f"fall_{l}_{w}".lower()
        out.append(dict(id=i, date="1914-01-02", until=1925, who=l, title=title, text=text, need=[f"war:{l}:{w}", f"holds:{w}:{l}"], disputed=None, choices=[ch("Ask for terms", real, stability=-.10, prestige=-10), ch("Fight on", not real, stability=.03, prestige=5)]))
        out.append(dict(id=i + "_terms", date="1914-01-02", until=1925, who=w, title="The Terms", text="They have asked for peace. Your generals want everything, your diplomats want something that will last.", need=[f"war:{l}:{w}"], after=[(i, 0, l)], disputed=None,
          choices=[ch("Take the borderlands", True, take=(l, land), peace_with=[l], prestige=6), ch("Make them a subject", False, subject=l, peace_with=[l], prestige=-6), ch("A peace without revenge", False, peace_with=[l], opinion={l: 40}, prestige=10)]))
    return out
