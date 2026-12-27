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

def c(label, real=False, **fx): return dict(label=label, result="", historical=real, effects=fx)
def t(who, at, n, men): return dict(who=who, at=at, n=n, men=men)
R = []; RULES = {}
def r(id, who, foe, start, until, rule, title, text, art, go, troops, stay, times=1):
    for k in range(times):
        i = f"rail_{id}" + (f"_{k + 1}" if times > 1 else ""); RULES["ww1_" + i] = f"{start.replace('-', '')} {until.replace('-', '')} {rule} {k}"
        R.append(dict(id=i, date=start, until=int(until[:4]) + 1, who=who, title=title, text=text, article=art, need=[f"war:{who}:{foe}"], after=[], disputed=None, choices=[c(go, True, troops=troops), c(stay, stability=-.02)]))

r("east15","GER","RUS","1915-05-20","1915-12-31","holds RUS GER < 25","Everything East for the Summer","The west can wait behind its wire. The General Staff has decided that Russia must be thrown back this year, and trains are rolling to Galicia and Poland by day and night.","Great Retreat (Russian)","Send the divisions east",[t("GER",(22.5,52),8,4500),t("AUH",(23,50),4,3000)],"Keep them in France",2)
r("east16","GER","RUS","1916-09-10","1917-06-30","holds RUS GER < 38","One More Push in the East","Hindenburg and Ludendorff now command everywhere, and both made their names in the east. They want Russia out of the war before anything else.","Paul von Hindenburg","Reinforce the eastern armies",[t("GER",(25,53.5),8,4500),t("AUH",(25.4,50),4,3000)],"Hold what we have",2)
r("east17","GER","RUS","1917-07-15","1918-02-28","holds RUS GER < 48","The Door Stands Open","The Russian trenches are half empty. Whole regiments have gone home to take their share of the land, and patrols come back with nothing to report.","Operation Faustschlag","Advance",[t("GER",(26,55),9,4500),t("AUH",(26.5,49),4,3000)],"Wait for the talks",2)
r("france","FRA","GER","1914-08-30","1918-10-31","lost FRA > 17","Every Man to the Front","The Germans have come further than anyone thought they could. Garrisons, recruits and men on leave are put on trains, and London sends what it has.","Western Front (World War I)","Throw everything in",[t("FRA",(3.2,48.9),8,4000),t("GBR",(2.6,49.8),4,3500)],"Shorten the line",3)
r("germany","GER","FRA","1914-08-20","1918-08-31","lost GER > 9","The Homeland in Danger","Enemy troops stand on German soil, and refugees are filling the roads. The Landwehr is called up and divisions are taken from the other front.","Landwehr","Call out the Landwehr",[t("GER",(7.8,49.6),5,3500),t("GER",(19.5,53.6),5,3500)],"Trust the fortresses",3)
r("austria","AUH","RUS","1914-09-01","1918-09-30","lost AUH > 17","A German Brace for the Habsburg Army","The Carpathian passes are failing, and behind them lies the road to Budapest. Berlin sends divisions and, along with them, its own generals.","Eastern Front (World War I)","Accept German help",[t("AUH",(21.8,48.6),6,3000),t("GER",(21.6,49.4),4,3500)],"Manage alone",3)
r("italy","ITA","AUH","1915-07-01","1918-10-15","lost ITA > 20","Allied Trains Through the Alps","The army is falling back toward the plain. French and British divisions are on their way through the tunnels, and the boys born in 1899 have been called up.","Battle of Caporetto","Stand at the river",[t("ITA",(12,45.6),6,3500),t("FRA",(11.4,45.5),2,3000),t("GBR",(11.8,45.6),2,3000)],"Fall back to the Mincio",2)
r("russia","RUS","GER","1914-08-15","1917-02-28","lost RUS > 27","The Second Class of Reserves","The line has been pulled back again. Fathers and only sons are called up now, and in some companies there is one rifle for two men.","Imperial Russian Army","Call them up",[t("RUS",(28,53.5),9,3500)],"Trade land for time",2)
r("serbia","SER","AUH","1914-08-10","1915-09-30","lost SER > 45","The Third Levy Goes Up the Line","Grandfathers in peasant coats take the places of the fallen. They know the hills, and they know what happens to villages when the front moves through.","Serbian campaign","Hold the hills",[t("SER",(20.4,43.9),5,2500)],"Withdraw to the south",2)
r("ottomans","OTT","RUS","1914-12-01","1918-08-31","lost OTT > 24","The Last Reserves of Anatolia","Too much has been lost on too many fronts. Boys and men past forty are taken from the villages, and many fields will not be sown.","Ottoman Army (1861–1922)","Call up the reserves",[t("OTT",(38.5,39),5,3000),t("OTT",(37,35.5),3,2500)],"Spare the villages",2)
r("usa17","USA","GER","1917-06-26","1917-12-31","always","The First Convoy at Saint-Nazaire","The first American division comes ashore at Saint-Nazaire. Most of the men have been soldiers for a few weeks, but the crowds in Paris do not care.","American Expeditionary Forces","Land the First Division",[t("USA",(5.6,48.6),4,3500)],"Train them at home first")
r("usa18","USA","GER","1918-04-01","1918-10-31","always","A Quarter of a Million a Month","American soldiers now land in France faster than the enemy can replace his losses. They bring new boots, good teeth and an expensive currency.","American Expeditionary Forces","Send them all",[t("USA",(5.2,49.1),7,5500)],"Slow the convoys")
r("hundred","FRA","GER","1918-07-25","1918-11-05","lost FRA > 2","The Hundred Days Begin","Foch, now a marshal, has the men, the tanks and the aeroplanes. He means to strike one blow after another and never let the enemy rest.","Hundred Days Offensive","Attack along the whole front",[t("FRA",(3.6,49.3),7,5000),t("GBR",(2.7,50),6,5000),t("USA",(5.3,49.3),5,5000)],"Wait for 1919",2)
r("saloniki","FRA","BUL","1918-09-14","1918-10-10","always","The Forgotten Army Moves","For three years the army at Salonika was called the largest prison camp in Europe. Now its guns have been hauled up the mountains, and the Serbs are asking to go first.","Vardar offensive","Break through",[t("FRA",(22,41),4,4000),t("SER",(21.8,41),4,3000),t("GRE",(22.6,41),2,3000)],"Leave it quiet")
def build(live): return [e for e in R if e["who"] in live]
