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

O = [
("off_marne","1914-09-05","FRA","GER",(3.5,48.9),6,4000,"The Marne","German armies are within reach of Paris and have turned east of the city, showing their flank. Joffre orders a halt to the retreat and a general attack.","Attack along the whole line","Fall back behind the Seine","First Battle of the Marne"),
("off_galicia","1914-08-23","RUS","AUH",(24,50),7,4000,"Into Galicia","Four Russian armies stand ready on the Austrian border. Lemberg, the fourth city of the Habsburg empire, lies a few days' march away.","Advance on Lemberg","Wait for the second wave","Battle of Galicia"),
("off_masuria","1915-02-07","GER","RUS",(22,54),5,3500,"Snow in Masuria","Hindenburg wants to trap a Russian army in the forests on the East Prussian border. The snow lies waist deep in places and the guns must be pulled by double teams.","Attack through the snow","Wait for spring","Second Battle of the Masurian Lakes"),
("off_loos","1915-09-25","GBR","GER",(2.8,50.5),4,3000,"Loos","The French want a joint attack. The ground around Loos is flat and overlooked, shells are short, and the army plans to use gas for the first time.","Attack beside the French","Refuse until the guns are ready","Battle of Loos"),
("off_champagne","1915-09-25","FRA","GER",(4.6,49.2),5,4000,"Autumn in Champagne","Joffre has gathered the largest French attack so far on the bare chalk of Champagne. He believes one hard blow can break the German line.","Order the attack","Keep the reserves","Second Battle of Champagne"),
("off_gorlice","1915-05-02","GER","RUS",(21.2,49.7),8,5000,"The Gap at Gorlice","German divisions have been moved east in secret under Mackensen. The Russian trenches near Gorlice are shallow and their batteries have few shells left.","Break the line","Send the divisions back west","Gorlice–Tarnów offensive"),
("off_serbia","1915-10-06","AUH","SER",(20.5,44.8),5,3500,"Across the Danube Again","Serbia threw back three invasions in 1914. This time German and Bulgarian armies take part and the attack comes from two sides.","Cross the rivers","Leave Serbia alone","Serbian campaign (1915)"),
("off_verdun","1916-02-21","GER","FRA",(5.4,49.2),7,6000,"Verdun","Falkenhayn has massed more than a thousand guns around the fortress town. Whether he wanted the town itself or only to wear out the French army is still argued over.","Open the bombardment","Call it off","Battle of Verdun"),
("off_brusilov","1916-06-04","RUS","AUH",(25.3,50.5),9,5000,"Brusilov's Way","General Brusilov proposes to attack in many places at once after short, exact shelling, so that the enemy cannot tell where to send help.","Let Brusilov attack","Wait for the northern armies","Brusilov offensive"),
("off_somme","1916-07-01","GBR","GER",(2.7,50.0),5,4500,"The First of July","After a week of shelling, the volunteers of 1914 are to climb out of their trenches along the Somme. Many of the German dugouts are deeper than the shells can reach.","Attack at half past seven","Put it off again","Battle of the Somme"),
("off_romania","1916-08-27","ROM","AUH",(25.5,45.8),5,2500,"Into Transylvania","Romania has joined the Allies and its army enters Transylvania. The passes are lightly held, but the southern border lies open behind it.","Advance into Transylvania","Guard the Danube first","Battle of Transylvania"),
("off_isonzo","1916-08-06","ITA","AUH",(13.6,45.9),4,3500,"The Sixth Time on the Isonzo","Cadorna has attacked along this river five times with little to show. Now guns have been brought back quickly from the Trentino, and Gorizia lies just across the water.","Attack Gorizia","Rest the army","Sixth Battle of the Isonzo"),
("off_arras","1917-04-09","GBR","GER",(2.8,50.3),4,3000,"Easter at Arras","Miners have linked the old quarries under Arras into tunnels that hide thousands of men. Snow is falling as the Canadians wait below Vimy Ridge.","Attack on Easter Monday","Wait for better weather","Battle of Arras (1917)"),
("off_nivelle","1917-04-16","FRA","GER",(3.7,49.4),6,4000,"Nivelle's Promise","The new commander promises a break in the line within two days. The Germans have captured his plans and hold the high ground of the Chemin des Dames.","Trust Nivelle","Stop the attack","Nivelle offensive"),
("off_passchendaele","1917-07-31","GBR","GER",(3.0,50.9),4,4000,"Third Ypres","Haig wants the ridge above Ypres and, behind it, the submarine ports. The shelling has broken the drains of the low ground, and rain is coming.","Begin the attack","Listen to the doubters","Battle of Passchendaele"),
("off_caporetto","1917-10-24","AUH","ITA",(13.5,46.2),6,4000,"Fog on the Upper Isonzo","German mountain troops have joined the Austrians on the upper Isonzo. They are to pass by strongpoints and push down the valleys.","Attack in the fog","Hold the mountains","Battle of Caporetto"),
("off_gaza","1917-10-31","GBR","OTT",(34.8,31.2),3,3000,"Beersheba","Two attacks on Gaza have failed. Allenby plans to strike inland at Beersheba, where success depends on taking the wells before nightfall.","Strike at Beersheba","Try Gaza again","Battle of Beersheba (1917)"),
("off_michael","1918-03-21","GER","GBR",(2.9,49.9),9,6500,"The Last Throw","Divisions freed in the east are packed behind the western front. Ludendorff must win before the Americans arrive in strength.","Attack","Offer talks on Belgium","German spring offensive"),
("off_piave","1918-06-15","AUH","ITA",(12.3,45.8),5,3000,"The Piave in Flood","The army is hungry and its shells are few. Vienna still orders an attack across the Piave to match the German effort in France.","Cross the river","Refuse Berlin","Second Battle of the Piave River"),
("off_marne2","1918-07-18","FRA","GER",(3.3,49.2),6,4500,"From the Woods of Villers-Cotterêts","The Germans have crossed the Marne once more. Behind the forest Mangin has hidden hundreds of light tanks, with American divisions beside his own.","Strike the open flank","Only hold the river","Second Battle of the Marne"),
("off_amiens","1918-08-08","GBR","GER",(2.5,49.9),5,4000,"Amiens","Canadians and Australians have been moved in secret, with more than four hundred tanks and no warning bombardment.","Attack at dawn","Save the tanks for 1919","Battle of Amiens (1918)"),
("off_argonne","1918-09-26","USA","GER",(5.1,49.3),6,6000,"Meuse-Argonne","The largest American army ever gathered faces wooded hills that the Germans have fortified for four years. Many of the men have never been under fire.","Advance into the Argonne","Train them longer","Meuse–Argonne offensive"),
("off_veneto","1918-10-24","ITA","AUH",(12.3,45.9),5,4000,"Vittorio Veneto","A year to the day after Caporetto, Diaz sends his army over the Piave. Behind the Austrian line, Hungary is already calling its soldiers home.","Cross the Piave","Wait for the armistice","Battle of Vittorio Veneto"),
("off_megiddo","1918-09-19","GBR","OTT",(35.1,32.5),3,3000,"The Plain of Megiddo","Allenby has made the enemy believe he will attack by the Jordan. His cavalry waits by the coast instead.","Open the coast road","Stay at Jerusalem","Battle of Megiddo (1918)"),
("off_dobro","1918-09-15","SER","BUL",(22,41.2),3,2500,"Dobro Pole","For three years the Serbian army has looked at its own mountains from Greek soil. With French guns behind it, the peak of Dobro Pole is within reach.","Go home","Wait for the others","Battle of Dobro Pole"),
]
def build(live):
    out = []
    for i, d, who, foe, at, n, men, title, text, go, hold, art in O:
        if who not in live or foe not in live: continue
        out.append(dict(id=i, date=d, who=who, title=title, text=text, article=art, need=[f"war:{who}:{foe}"], after=[], disputed=None, choices=[
            dict(label=go, result="", historical=True, effects={"troops": [dict(who=who, at=at, n=n, men=men), dict(who=foe, at=at, n=n, men=round(men * .85, -2))], "money": -60}), dict(label=hold, result="", historical=False, effects={"stability": -.02, "prestige": -3})]))
    return out
