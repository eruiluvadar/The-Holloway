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
def e(id, date, who, title, text, art, *ch, need=(), after=()): return dict(id="end_" + id, date=date, who=who, title=title, text=text, article=art, need=list(need), after=list(after), disputed=None, choices=list(ch))
def build(live): return [
 e("dissolve", "1918-10-31", "AUH", "Eleven Peoples Go Home", "Prague has declared independence, Zagreb has left, Budapest wants its soldiers back. The regiments at the front are asking which country they now belong to.", "Dissolution of Austria-Hungary",
   c("Let the peoples go", True, hand=[("CZS", "AUH", "CZE SVK"), ("HUN", "AUH", "HUN"), ("SER", "AUH", "HRV SVN BIH SRB"), ("ROM", "AUH", "ROU"), ("POL", "AUH", "POL UKR:0,0,90,90:AUH"), ("UPR", "AUH", "UKR:0,0,90,90:RUS"), ("SER", "AUH", "SRB MKD MNE XKX:0,0,90,90:SER"), ("ROM", "AUH", "ROU:0,0,90,90:ROM"), ("ITA", "AUH", "ITA")], form="raus", ideology=0, stability=-.05), c("Hold the empire together by force", stability=-.18, prestige=-10), need=["war:AUH:ITA"]),
 e("poland_ger", "1918-11-11", "GER", "Pilsudski Arrives in Warsaw", "Jozef Pilsudski, just freed from Magdeburg fortress, has taken command in Warsaw. German garrisons are being disarmed in the streets, often without a shot.", "Józef Piłsudski",
   c("Leave Poland", True, hand=[("POL", "GER", "POL:15.8,51.4,19.3,53.7"), ("POL", "GER", "POL:19.3,49,24.5,54.6:RUS"), ("POL", "RUS", "POL"), ("FRA", "GER", "FRA"), ("LTU", "GER", "LTU:20.9,53.9,27,56.5:RUS"), ("LVA", "GER", "LVA"), ("EST", "GER", "EST"), ("BEL", "GER", "BEL"), ("UPR", "GER", "UKR"), ("RUS", "GER", "BLR")]), c("Fight for the eastern provinces", stability=-.08, prestige=-8), after=[("ger_november", 0, "GER")]),
 e("memel", "1923-01-15", "GER", "Shots in Memel", "Since the peace treaty the port of Memel has been cut from Germany and run by a French prefect. Armed men from Lithuania, some of them soldiers in plain clothes, have now taken the town, and Paris has only a few hundred riflemen there.", "Klaipėda Revolt",
   c("Protest and do nothing", True, hand=[("LTU", "GER", "LTU:20.5,55,22.8,55.9:GER")], stability=-.02, prestige=-2), c("Send the Reichswehr", stability=.02, prestige=-8, opinion=dict(FRA=-40), money=-80), after=[("ger_november", 0, "GER")]),
 e("ukraine_red", "1919-12-16", "RUS", "The Red Flag Over Kyiv Again", "Kyiv has changed hands more than a dozen times in two years. The Red Army now enters it once more, and the leaders of the Ukrainian republic are left with a few trains and a guerrilla war.", "Ukrainian–Soviet War",
   c("Set up a Soviet Ukraine", True, hand=[("RUS", "UPR", "UKR MDA BLR RUS:0,0,90,90:RUS")], stability=.02), c("Let Ukraine choose", stability=-.04, prestige=4), after=[("rus_ukraine", 0, "RUS")]),
]
