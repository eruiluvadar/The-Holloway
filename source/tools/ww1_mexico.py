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

def c(l, r=False, **f): return dict(label=l, result="", historical=r, effects=f)
def e(id, date, who, title, text, art, *ch, need=(), after=()): return dict(id="mx_" + id, date=date, who=who, title=title, text=text, article=art, need=list(need), after=list(after), disputed=None, choices=list(ch))
W = ["war:SON:MEX"]
E = [
e("torreon","1914-04-02","SON","Villa Takes Torreón","The Division of the North arrived by train, with its own hospital cars. The railway junction is yours, and so is the road to the capital.","Pancho Villa",c("Push on to Zacatecas",True,manpower=6000,prestige=5),c("Stop and collect taxes",money=80),need=W),
e("coal","1914-05-15","SON","No Coal for Villa","Carranza is holding back the coal for Villa's trains. He does not want him to reach Mexico City first.","Venustiano Carranza",c("Hold it back",True,stability=-.05),c("Let the trains run",stability=.03,manpower=4000),need=W),
e("zacatecas","1914-06-23","SON","The Hills Above Zacatecas","The federal army's last strong position has fallen in a single afternoon. The streets cannot be walked for the dead.","Battle of Zacatecas (1914)",c("Offer Huerta's soldiers a pardon",True,stability=.04),c("Take no prisoners",stability=-.05,prestige=-8),need=W),
e("huerta_press","1914-02-15","MEX","Drafted at the Bullfight","Recruiting officers are waiting outside cinemas and bullrings. Whole audiences are being marched to the barracks.","Victoriano Huerta",c("Fill the ranks",True,manpower=20000,stability=-.10),c("Rely on volunteers",stability=.02),need=W),
e("huerta_debt","1914-01-13","MEX","Mexico Stops Paying","The treasury can no longer meet the interest on its foreign loans, and the banks are printing their own notes.","Economic history of Mexico",c("Suspend payments",True,money=120,stability=-.06,prestige=-6),c("Pledge the customs revenue",money=-60,opinion=dict(GBR=15,USA=10)),need=W),
e("capital","1914-08-15","SON","The Capital Opens Its Gates","General Obregón has ridden into Mexico City. The federal army has signed its own dissolution on the mudguard of a car.","Álvaro Obregón",c("Form the government of Mexico",True,hand=[("SON","MEX","MEX")],form="mex_p",capital=(-99.1,19.4),stability=.08,prestige=8),c("Remain a northern republic",stability=.03,opinion=dict(USA=-15)),after=[("mex_huerta",0,"MEX")]),
e("convention","1914-10-10","SON","The Convention at Aguascalientes","The victors have met in a theatre to decide who won. They signed a flag, and then began to argue.","Convention of Aguascalientes",c("Carranza refuses to step down",True,stability=-.12),c("Accept a neutral president",stability=.06),after=[("mx_capital",0,"SON")]),
e("celaya","1915-04-13","SON","Barbed Wire at Celaya","Obregón has read the news from Europe and dug trenches. Villa has ordered the cavalry to charge them, again.","Battle of Celaya",c("Hold the trenches",True,manpower=-9000,stability=.08,prestige=5),c("Offer Villa the north",stability=.02,prestige=-4),after=[("mx_convention",0,"SON")]),
e("land","1915-01-06","SON","The Land Decree","Zapata's villages have been taking back their fields without asking. A decree could make that lawful, and yours.","Emiliano Zapata",c("Promise the land back",True,stability=.06,money=-60),c("Protect the estates",money=80,stability=-.08),after=[("mx_capital",0,"SON")]),
e("columbus","1916-03-09","SON","Villa Crosses the Border","Villa's riders have burned part of Columbus, New Mexico. An American army is already coming after him, without permission.","Battle of Columbus (1916)",c("Protest, and stay out of its way",True,opinion=dict(USA=-30),stability=-.03),c("Block the road south",war=["SON","USA"],stability=.05),after=[("mx_celaya",0,"SON")]),
e("pershing","1916-03-15","USA","Looking for Villa","General Pershing has aeroplanes, lorries and ten thousand men, and no idea where Villa is.","Pancho Villa Expedition",c("Send them in",True,money=-120,opinion=dict(SON=-25)),c("Guard the border only",money=-40),after=[("mx_celaya",0,"SON")]),
e("constitution","1917-02-05","SON","The Querétaro Constitution","The delegates have gone further than Carranza wanted: land, labour rights, and everything under the ground belongs to the nation.","Constitution of Mexico",c("Proclaim it",True,stability=.10,prestige=8,opinion=dict(USA=-15,GBR=-10)),c("Strike out the oil clause",money=150,stability=-.04),after=[("mx_capital",0,"SON")]),
e("zapata","1919-04-10","SON","The Ambush at Chinameca","A colonel pretended to change sides, and his guard of honour raised its rifles in salute. In the villages they say it was another man who died.","Emiliano Zapata",c("Reward the colonel",True,stability=-.05,prestige=-6),c("Make peace with Morelos",stability=.06),after=[("mx_capital",0,"SON")]),
]
def build(live): return [x for x in E if x["who"] in live]
