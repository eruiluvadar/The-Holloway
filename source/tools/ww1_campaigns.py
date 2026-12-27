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
def e(id, date, who, title, text, art, *ch, need=(), after=()): return dict(id=id, date=date, who=who, title=title, text=text, article=art, need=list(need), after=list(after), disputed=None, choices=list(ch))
def t(who, at, n, men): return dict(who=who, at=at, n=n, men=men)
G = (26.2, 40.2); GO = "war:GBR:OTT"
def build(live): return [

 e("gal_plan","1915-01-13","GBR","By Ships Alone","Churchill tells the War Council that old battleships could force the Dardanelles and appear before Constantinople. Few in the room ask what happens if they cannot.","Gallipoli campaign",
   c("Prepare a naval attack",True,money=-50),c("Keep every ship and man for France",stability=.01,prestige=-1),need=[GO]),
 e("gal_forts","1915-02-19","GBR","The Outer Forts","British and French warships open fire on the forts at the mouth of the straits. Bad weather stops them, and landing parties find some guns still whole.","Naval operations in the Dardanelles campaign",
   c("Sweep the mines and go on",True,money=-40),c("Withdraw before it grows",prestige=-4),need=[GO],after=[("gal_plan",0,"GBR")]),
 e("gal_sanders","1915-03-24","OTT","Five Weeks to Dig","After the ships fail, Enver gives the defence of the straits to the German general Liman von Sanders. Roads are built, wire is laid under water, and divisions are held back from the shore.","Otto Liman von Sanders",
   c("Fortify the peninsula",True,troops=[t("OTT",G,3,3000)],money=-60),c("Keep the army around the capital",stability=.01,prestige=-2),need=[GO],after=[("gal_forts",0,"GBR")]),
 e("gal_landing","1915-04-25","GBR","Boats Before Sunrise","British troops go ashore at five beaches around Cape Helles, and Australians and New Zealanders further north. At Sedd el Bahr men are shot down as they leave an old collier. The French land on the Asian side to draw fire.","Landing at Cape Helles",
   c("Land and hold the beaches",True,occupy=dict(who="GBR",**{"from":"OTT"},at=G,n=1),troops=[t("GBR",G,1,9000),t("FRA",G,1,4000),t("OTT",(26.8,40.7),3,3500)],money=-80),c("Turn the ships around",stability=-.03,prestige=-6),need=[GO],after=[("gal_forts",0,"GBR")]),
 e("gal_57","1915-04-25","OTT","The Fifty-Seventh Regiment","Lieutenant Colonel Mustafa Kemal marches to the sound of the guns without waiting for orders and throws his regiment at the heights above the northern landing. Most of the regiment will not come back.","Landing at Anzac Cove",
   c("Hold the heights at any price",True,troops=[t("OTT",(26.6,40.5),3,3000)],stability=.04,manpower=-9000),c("Fall back to the Bulair lines",stability=-.05),need=[GO],after=[("gal_landing",0,"GBR")]),
 e("gal_krithia","1915-06-04","GBR","A Village Out of Reach","For the third time the troops at Helles attack toward Krithia, a village they were meant to reach on the first day. They gain a few hundred metres of ground.","Third Battle of Krithia",
   c("Send more divisions",True,manpower=-12000,money=-50),c("Dig in and wait",stability=-.01),need=[GO],after=[("gal_landing",0,"GBR")]),
 e("gal_truce","1915-05-24","OTT","One Day Without Shooting","The dead lie so thick between the trenches at Anzac that both sides agree to a truce of several hours. Men who tried to kill each other share cigarettes over the graves.","Third attack on Anzac Cove",
   c("Agree to the truce",True,stability=.02),c("Refuse it",stability=-.02),need=[GO],after=[("gal_landing",0,"GBR")]),
 e("gal_suvla","1915-08-06","GBR","Suvla Bay","Fresh divisions land at Suvla by night against a thin defence. Their commander stays on his ship while the hills ahead stand almost empty.","Landing at Suvla Bay",
   c("Land at Suvla",True,troops=[t("GBR",G,1,7000),t("OTT",(26.7,40.6),3,3000)],money=-60),c("Hold the old beaches only",prestige=-2),need=[GO],after=[("gal_landing",0,"GBR")]),
 e("gal_lonepine","1915-08-06","AST","Lone Pine","To draw attention from the main attack, the Australians storm the covered trenches at Lone Pine and fight for them in the dark for four days. Seven of them receive the Victoria Cross.","Battle of Lone Pine",
   c("Attack Lone Pine",True,manpower=-2300,prestige=5),c("Object to a mere diversion",opinion=dict(GBR=-10)),need=[GO],after=[("gal_landing",0,"GBR")]),
 e("gal_letter","1915-09-23","AST","A Letter From the Peninsula","Keith Murdoch, a journalist, writes to his prime minister about failed plans, sickness and the feeling of the men toward their generals. The letter soon reaches the British cabinet.","Keith Murdoch",
   c("Pass the letter to London",True,opinion=dict(GBR=-5),stability=.01),c("Keep it quiet",stability=-.02),need=[GO],after=[("gal_landing",0,"GBR")]),
 e("gal_monro","1915-10-31","GBR","He Came, He Saw","General Monro replaces Hamilton and after a short look at the beaches advises leaving. Kitchener refuses to believe it until he has gone there himself.","Charles Monro",
   c("Accept that it has failed",True,stability=-.03,prestige=-5),c("Ask for more divisions",money=-120,manpower=-20000),need=[GO],after=[("gal_suvla",0,"GBR")]),
 e("gal_storm","1915-11-27","GBR","Flood and Frost","Rain fills the trenches at Suvla, and then the water freezes. Sentries are found dead at their posts, and thousands are taken off with frostbite.","Gallipoli campaign",
   c("Evacuate the sick",True,manpower=-15000,money=-30),c("Report it as minor losses",stability=-.03),need=[GO],after=[("gal_landing",0,"GBR")]),
 e("gal_evacuation","1916-01-09","GBR","Gone in the Night","Anzac and Suvla were emptied before Christmas, and now the last men leave Helles. Rifles rigged with dripping water go on firing at nobody. It is the best managed part of the whole campaign.","Gallipoli campaign",
   c("Leave the peninsula",True,occupy=dict(who="OTT",**{"from":"GBR"},at=G,n=1),prestige=-10,stability=-.04),c("Hold on at Helles",money=-150,manpower=-25000),need=[GO],after=[("gal_landing",0,"GBR")]),
 e("gal_victory","1916-01-10","OTT","The Straits Are Shut","The enemy has gone. The army has lost several tens of thousands of dead, many of them from the schools of the empire, but the capital is safe and the road to Russia stays closed.","Gallipoli campaign",
   c("Announce the victory",True,stability=.08,prestige=10),c("Send the army east at once",troops=[t("OTT",(41.3,39.9),5,3000)],stability=.02),need=[GO],after=[("gal_evacuation",0,"GBR")]),
 e("gal_commission","1917-02-12","GBR","The Commission Reports","A commission on the Dardanelles publishes its first report. It finds that the plan was not thought through and that doubts were not spoken aloud.","Dardanelles Commission",
   c("Publish it in wartime",True,stability=-.02,prestige=2),c("Hold it back until peace",stability=-.03),after=[("gal_evacuation",0,"GBR")]),

 e("lib_gasr","1915-04-29","ITA","Qasr Bu Hadi","Colonel Miani marches into the Sirte with Italian troops and Libyan irregulars. In the middle of the fight the irregulars turn their rifles around. Hundreds are killed, and the guns and baggage are lost.","Battle of Gasr Bu Hadi",
   c("Pull back to the coast",True,manpower=-10000,stability=-.03,prestige=-6),c("Send an army into the Sirte",war=["ITA","SNU"],troops=[t("ITA",(16,31.5),3,3000)],money=-120)),
 e("lib_sollum","1915-11-24","GBR","The Western Desert Opens","The Senussi have crossed the Egyptian border, and Sollum is given up. A force of yeomen, New Zealanders and armoured cars is put together at Mersa Matruh.","Senussi campaign",
   c("Form the Western Frontier Force",True,troops=[t("GBR",(27.2,31.3),1,3000),t("SNU",(25.2,31.5),2,1500)],money=-40),c("Pay them to go home",money=-90,prestige=-4),need=["war:GBR:SNU"]),
 e("lib_aqaqir","1916-02-26","GBR","A Charge at Agagia","The Dorset Yeomanry charges across open sand at the Senussi rearguard and takes Jafar al-Askari prisoner. The charge costs almost a third of the horsemen.","Action of Agagia",
   c("Retake Sollum",True,prestige=4,manpower=-700),c("Stop at the wells",stability=.01),need=["war:GBR:SNU"],after=[("lib_sollum",0,"GBR")]),
 e("lib_republic","1918-11-16","ITA","A Republic at Misurata","Leaders from Tripolitania meet in a mosque and proclaim a republic, one of the first in the Arab world. Rome will not recognise it, but has no army there to end it.","Tripolitanian Republic",
   c("Talk instead of fighting",True,prestige=-3,stability=.01),c("Send divisions from the Piave",money=-150,stability=-.05)),
 e("lib_statute","1919-06-01","ITA","A Statute for Tripolitania","Italy grants the Tripolitanians a basic law, with citizenship of a kind and an elected parliament. Hardly any of it is ever carried out.","Tripolitanian Republic",
   c("Grant the statute",True,stability=.02,prestige=1),c("Rule by decree",stability=-.02,prestige=-2),after=[("lib_republic",0,"ITA")]),
 e("lib_misrata","1922-01-26","ITA","Volpi Lands at Misurata","Governor Volpi has lost patience with talks and lands troops at Misurata without asking Rome first. The reconquest of Libya has begun, and it will take ten years and cost a great many Libyan lives.","Pacification of Libya",
   c("Back the governor",True,troops=[t("ITA",(15.1,32.2),2,3000)],money=-80,prestige=2),c("Recall Volpi",stability=-.02,prestige=-2)),
 e("lib_cyrenaica","1923-03-06","ITA","The Agreements Are Torn Up","General Bongiovanni seizes the mixed camps in Cyrenaica and declares every agreement with the Senussi dead. In the hills an old teacher named Omar al-Mukhtar begins to gather men.","Omar al-Mukhtar",
   c("Attack the Senussi camps",True,war=["ITA","SNU"],troops=[t("ITA",(21.5,32.3),2,3000),t("SNU",(22.3,31.8),3,1500)],money=-90),c("Keep the peace with the emir",stability=.02,prestige=-2)),

 e("bal_division","1915-12-01","AUH","Two Governors for One Country","Serbia has no soil left under its own flag. Vienna and Sofia draw a line along the Morava: the west gets an Austrian military governor in Belgrade, and Macedonia and the south east go to Bulgaria, which means to make Bulgarians of the people there.","Austro-Hungarian occupation of Serbia",
   c("Divide the country with Bulgaria",True,zones=[("AUH","SER",[1952,2378,2418,4300]),("BUL","SER",[75,77,1197,1442,1953,3983,3984,3991,4420,4429,4438]),("AUH","BUL",[1952,2378,2418,4300]),("BUL","AUH",[75,77,1197,1442,1953,3983,3984,3991,4420,4429,4438]),("AUH","GER",[1952,2378,2418,4300]),("BUL","GER",[75,77,1197,1442,1953,3983,3984,3991,4420,4429,4438])],prestige=3),c("Offer the Serbs a separate peace",stability=-.03,opinion=dict(BUL=-30)),need=["holds:AUH:SER"]),
 e("bal_surdulica","1915-12-15","BUL","The Teachers of Surdulica","In the Bulgarian zone Serbian priests, teachers and officials are taken away for internment, and many are killed on the road at Surdulica. Schools and churches change their language.","Surdulica massacre",
   c("Let the officers go on",True,stability=-.02,prestige=-8,opinion=dict(SER=-50)),c("Put the guilty before a court",stability=.01,prestige=2),need=["war:BUL:SER"],after=[("bal_division",0,"AUH")]),
 e("bal_lovcen","1916-01-08","AUH","The Black Mountain","Guns on warships and high ledges open fire on Mount Lovcen above the bay of Kotor. If it falls, the Montenegrin capital lies just behind it.","Montenegrin campaign",
   c("Storm Lovcen",True,troops=[t("AUH",(18.8,42.5),3,3000),t("MNT",(19,42.6),2,1500)]),c("Only blockade the coast",prestige=-2),need=["war:AUH:MNT"]),
 e("bal_mnt_ends","1916-01-25","MNT","Arms Laid Down at Cetinje","King Nikola has sailed for Italy and left orders nobody can follow. The army is told to go home, and an Austrian governor moves into the palace.","Montenegrin campaign",
   c("Lay down the arms",True,zones=[("AUH","MNT",[74,3450,3881])],stability=-.08),c("Fight on in the hills",manpower=-4000,stability=-.04),need=["war:AUH:MNT"],after=[("bal_lovcen",0,"AUH")]),
 e("bal_durazzo","1916-02-27","AUH","Down the Albanian Coast","After Montenegro the Austrian corps marches on through Albania, where the last Serbs and the Italians are leaving by sea. Durazzo is entered while its warehouses still burn.","Battle of Durrës (1916)",
   c("Push on to the Vjosa",True,zones=[("AUH","ALB",[76,4301,2202,4443])],troops=[t("AUH",(19.8,41.3),2,3000),t("ITA",(19.6,40.5),1,3000)],opinion=dict(ITA=-10)),c("Stop at Shkoder",stability=.01),need=["war:AUH:ITA"]),
 e("bal_vlore","1914-12-26","ITA","Marines at Valona","Albania has had no working government since Prince Wied sailed away. Italian marines land at Valona to keep order, and stay.","Italian protectorate over Albania",
   c("Occupy Valona",True,zones=[("ITA","ALB",[4444])],prestige=2,money=-30),c("Leave Albania to itself",prestige=-1)),
 e("bal_gjirokaster","1917-06-03","ITA","A Protectorate Announced","General Ferrero proclaims in Gjirokaster the unity and independence of Albania under the protection of Italy. His allies read about it in the newspapers.","Italian protectorate over Albania",
   c("Proclaim the protectorate",True,prestige=3,opinion=dict(FRA=-8,GRE=-15,SER=-15)),c("Consult the allies first",stability=.01,opinion=dict(FRA=5)),after=[("bal_vlore",0,"ITA")]),
 e("bal_krivolak","1915-11-20","FRA","Too Late Up the Vardar","General Sarrail has marched up the Vardar to meet the Serbs, but the Bulgarians are between them. Winter is coming and the only way left is back to Salonika.","Battle of Krivolak",
   c("Fall back and hold Salonika",True,troops=[t("FRA",(22.9,40.7),2,4000),t("GBR",(22.9,40.7),2,3000),t("BUL",(22.6,41.4),3,3000)],prestige=-3),c("Bring everyone home",stability=.01,prestige=-7,opinion=dict(SER=-40)),need=["war:FRA:BUL"]),
 e("bal_florina","1916-08-17","BUL","The March on Florina","Bulgarian troops cross into Greek Macedonia, take Florina and push toward the lakes. Greece is not at war, and its garrisons have orders not to shoot.","Battle of Florina (Lerin)",
   c("Attack along the whole front",True,troops=[t("BUL",(21.6,41),4,3000),t("FRA",(22.4,40.8),2,3000),t("SER",(22.2,40.8),2,3000)],opinion=dict(GRE=-25)),c("Stay behind the border",prestige=-1),need=["war:BUL:FRA"],after=[("bal_krivolak",0,"FRA")]),
 e("bal_monastir","1916-11-19","SER","Back on Serbian Ground","After weeks on the peak of Kajmakcalan the Serbian army, with the French beside it, enters Bitola. It is a ruined town within reach of enemy guns, but it is the first piece of home.","Monastir offensive",
   c("Enter Bitola",True,troops=[t("SER",(21.4,40.9),2,3000),t("FRA",(21.6,40.8),2,3000),t("BUL",(21.5,41.4),3,3000)],stability=.06,prestige=6),c("Save the men for spring",stability=-.02),need=["war:SER:BUL"],after=[("bal_florina",0,"BUL")]),
 e("bal_doiran","1917-05-08","GBR","The Hills Above Doiran","For the second time in two weeks British battalions climb toward the Bulgarian positions at Lake Doiran in the dark. The defenders are well dug in, and the hills stay Bulgarian.","Battle of Doiran (1917)",
   c("Attack again",True,manpower=-12000,prestige=-3),c("Call off the second attack",stability=.01),need=["war:GBR:BUL"],after=[("bal_krivolak",0,"FRA")]),
 e("bal_skra","1918-05-30","GRE","Skra di Legen","The new Greek army goes into its first large battle and storms the fortified ridge of Skra. In Athens the news is read as proof that Venizelos chose the right side.","Battle of Skra-di-Legen",
   c("Storm the ridge",True,troops=[t("GRE",(22.4,41),3,3000),t("BUL",(22.4,41.3),2,3000)],stability=.03,prestige=6),c("Leave it to the French",prestige=-3),need=["war:GRE:BUL"]),

 e("west_brussels","1914-08-20","GER","Grey Columns Through Brussels","The forts of Liege have been broken by heavy howitzers, and the First Army marches through Brussels for three days without a pause. The Belgian army has withdrawn to Antwerp.","German invasion of Belgium (1914)",
   c("March on to France",True,zones=[("GER","BEL",[48,1219,1433,1869,49]),("GER","FRA",[48,1219,1433,1869,49]),("GER","LUX",[1869])],troops=[t("GER",(4.2,50.4),5,3000)],prestige=-3),c("Halt and offer terms to Belgium",stability=-.03,opinion=dict(GBR=5)),need=["war:GER:BEL"],after=[("germany_west",0,"GER")]),
 e("west_marneward","1914-08-27","GER","The Road to the Marne","After Mons and Charleroi the Allies are in retreat along the whole line. Lille, Cambrai and Saint-Quentin are left behind, and the soldiers are more tired than anyone in headquarters knows.","Great Retreat",
   c("Pursue them south",True,zones=[("GER","FRA",[3587,2312,2384])],troops=[t("GER",(3.6,49.6),4,3000),t("FRA",(2.9,48.9),6,3000)]),c("Stop to rest the armies",stability=.01,prestige=-2),need=["war:GER:FRA"],after=[("west_brussels",0,"GER")]),
 e("west_antwerp","1914-10-09","BEL","The Last Fort of Antwerp","Antwerp was meant to hold out for a year and has lasted eleven days under the heavy guns. The king leads what is left of the army down the coast to a small river called the Yser.","Siege of Antwerp (1914)",
   c("Retreat to the Yser",True,troops=[t("BEL",(3,51),1,3000),t("GBR",(2.9,50.8),2,3000)],stability=-.04,prestige=3),c("Surrender the army",stability=-.12,prestige=-10),need=["war:GER:BEL"],after=[("west_brussels",0,"GER")]),
 e("west_kolubara","1914-12-15","SER","The King Returns to Belgrade","Old King Peter went into the trenches and told his men they were free to go home, and they stayed. At the Kolubara they turned on the Austrians, and Belgrade is Serbian again.","Battle of Kolubara",
   c("Drive them over the rivers",True,zones=[("SER","AUH",[1952,2378,2418,4300,4420,1197])],troops=[t("SER",(20.2,44.4),4,2500)],stability=.08,prestige=8,manpower=-9000),c("Hold the hills",stability=.02),need=["war:AUH:SER"]),
]
