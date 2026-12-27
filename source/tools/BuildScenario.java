/*
 * The Holloway
 * Copyright (C) 2026 Ilúvatar
 *
 * This program is free software: you can redistribute it and/or modify
 * it under the terms of the GNU General Public License as published by
 * the Free Software Foundation, either version 3 of the License, or
 * (at your option) any later version.
 *
 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 * GNU General Public License for more details.
 *
 * You should have received a copy of the GNU General Public License
 * along with this program.  If not, see <https://www.gnu.org/licenses/>.
 */

import java.io.*; import java.lang.reflect.*; import java.nio.file.*; import java.util.*;

public class BuildScenario { static final String K = "age.of.civilizations2.jakowski.lukasz.";
  static Field f(Class<?> c, String n) throws Exception { for (Class<?> k = c; k != null; k = k.getSuperclass()) try { Field x = k.getDeclaredField(n); x.setAccessible(true); return x; } catch (NoSuchFieldException e) {} throw new NoSuchFieldException(c.getSimpleName() + "." + n); }
  static Object get(Object o, String n) throws Exception { return f(o.getClass(), n).get(o); }
  static void set(Object o, String n, Object v) throws Exception { Field x = f(o.getClass(), n); if (v instanceof String s && x.getType() == int.class) v = Integer.parseInt(s); if (v instanceof String s && x.getType() == List.class) { List<Integer> l = new ArrayList<>(); for (String q : s.split(",")) if (!q.isEmpty()) l.add(Integer.parseInt(q)); if (l.isEmpty()) throw new Exception("no provinces for " + o.getClass().getSimpleName()); v = l; } if (v instanceof Double d && x.getType() == float.class) v = d.floatValue(); x.set(o, v); }

  static Object make(String n) throws Exception { Class<?> c = Class.forName(K + n, false, BuildScenario.class.getClassLoader()); return sun.reflect.ReflectionFactory.getReflectionFactory().newConstructorForSerialization(c, Object.class.getDeclaredConstructor()).newInstance(); }
  static Object read(Path p) throws Exception { try (ObjectInputStream in = new ObjectInputStream(Files.newInputStream(p))) { return in.readObject(); } }
  static void write(Path p, Object o) throws Exception { try (ObjectOutputStream out = new ObjectOutputStream(Files.newOutputStream(p))) { out.writeObject(o); } read(p); }
  static Object pair(String[] x) throws Exception { Object o = make("Scenario_GameData_Diplomacy_Data"); set(o, "iCivA", x[1]); set(o, "iCivB", x[2]); set(o, "iValue", x[3]); return o; }
  @SuppressWarnings({"unchecked", "rawtypes"}) public static void main(String[] a) throws Exception { Path T = Path.of(a[1]), O = Path.of(a[2], a[3]); String t = T.getFileName().toString(), id = a[3]; boolean hist = a[4].equals("historical"); Files.createDirectories(O.resolve("events"));
    Object g = read(T.resolve(t)), d = read(T.resolve(t + "_D")), pd = read(T.resolve(t + "_PD")), ar = read(T.resolve(t + "_A")), co = read(T.resolve(t + "_C")), ev = read(T.resolve("events").resolve(t + "_E"));
    List waste = new ArrayList(), tags = new ArrayList(), caps = new ArrayList(), tech = new ArrayList(), hap = new ArrayList(), mon = new ArrayList(), tc = new ArrayList(), own = new ArrayList(), arm = new ArrayList(), evs = new ArrayList(), cores = new ArrayList();
    Map<String, List> dip = new HashMap<>(); for (String n : List.of("lAlliances", "lRelations", "lPacts", "lVassals", "lMilitaryAccess", "lDefensivePacts", "lGuarantee", "lTruces")) dip.put(n, new ArrayList()); Object colour = get(((List) get(d, "lAlliances")).get(0), "oColor"); Object e = null, trig = null, dec = null; Object and = Enum.valueOf((Class) Class.forName(K + "Event_Type"), "AND");
    for (String line : Files.readAllLines(Path.of(a[0]))) { String[] x = line.split("\t", -1); switch (x[0]) {
      case "CIV" -> { tags.add(x[1]); caps.add(Integer.parseInt(x[2])); tech.add(Float.parseFloat(x[3])); hap.add(Integer.parseInt(x[4])); mon.add(Integer.parseInt(x[5])); tc.add(new ArrayList()); }
      case "OWN" -> own.add(Integer.parseInt(x[2])); case "ARMY" -> { Object o = make("Scenario_GameData_Army"); set(o, "iProvinceID", x[1]); set(o, "iCivID", x[2]); set(o, "iArmy", x[3]); arm.add(o); }
      case "CORE" -> { Object p = make("Province_Cores_Provinces_GameData"); set(p, "iProvinceID", x[1]); List l = new ArrayList(); for (int i = 2; i + 1 < x.length; i += 2) { Object q = make("Province_Cores_Civs_GameData"); set(q, "iCivID", x[i]); set(q, "fPercPop", Double.parseDouble(x[i + 1])); l.add(q); } f(p.getClass(), "lCores").set(p, l); cores.add(p); }
      case "WASTE" -> { for (int i = 1; i < x.length; i++) waste.add(Integer.parseInt(x[i])); }
      case "VASSAL" -> { Object o = make("Scenario_GameData_Diplomacy_VassalsData"); set(o, "iCivID", x[1]); set(o, "iCivLordID", x[2]); dip.get("lVassals").add(o); }
      case "ALLY" -> { Object o = make("Scenario_GameData_Diplomacy_AlliancesData"); set(o, "sName", x[1]); set(o, "oColor", colour); List l = new ArrayList(); for (int i = 2; i < x.length; i++) l.add(Integer.parseInt(x[i])); f(o.getClass(), "lCivs").set(o, l); dip.get("lAlliances").add(o); }
      case "DEFENSE" -> dip.get("lDefensivePacts").add(pair(x)); case "GUARD" -> dip.get("lGuarantee").add(pair(x)); case "REL" -> dip.get("lRelations").add(pair(x));
      case "EVENT" -> { e = make("Event_GameData"); set(e, "sEventName", x[1]); set(e, "sEventTag", x[2]); set(e, "sEventPicture", x[3]); set(e, "iCivID_Recipient", x[4]); Object p = make("Event_PopUp"); set(p, "showPopUp", true); set(p, "sText", x[2]); set(e, "event_PopUp", p); trig = make("Event_Trigger"); set(trig, "triggerType", and); f(trig.getClass(), "lConditions").set(trig, new ArrayList()); f(e.getClass(), "lTriggers").set(e, new ArrayList(List.of(trig))); f(e.getClass(), "lDecisions").set(e, new ArrayList());
        for (String s : List.of("Since", "Until")) { Object q = make("Event_Date"); set(q, "iEventDay", x[5]); set(q, "iEventMonth", x[6]); set(q, "iEventYear", s.equals("Since") ? x[7] : x[8]); set(e, "eventDate_" + s, q); } evs.add(e); }
      case "COND" -> { Object c = make("Event_Conditions_" + x[1]); set(c, "conditionType", and); set(c, "iCivID", x[2]); if (x.length > 3) set(c, x[1].equals("DecisionTaken") ? "sTag" : x[1].equals("OccupyProvinces") ? "lProvinces" : "iCivID2", x[3]); if (x[1].equals("OccupyProvinces")) set(c, "iPercentage", 100); ((List) get(trig, "lConditions")).add(c); }
      case "CHOICE" -> { dec = make("Event_Decision"); set(dec, "sTitle", x[1]); set(dec, "iAIChance", hist ? (x[2].equals("1") ? 100 : 0) : 50); f(dec.getClass(), "lOutcomes").set(dec, new ArrayList()); ((List) get(e, "lDecisions")).add(dec); }
      case "OUT" -> { Object o = make("Event_Outcome_" + x[1]); for (int i = 2; i < x.length; i++) { int q = x[i].indexOf('='); set(o, x[i].substring(0, q), x[i].substring(q + 1)); } ((List) get(dec, "lOutcomes")).add(o); } } }
    f(g.getClass(), "lCivsTags").set(g, tags); f(g.getClass(), "lCivsCapitals").set(g, caps); f(g.getClass(), "lTechnologyLevels").set(g, tech); f(g.getClass(), "lTechnologyByContinents").set(g, tc); f(g.getClass(), "lHappiness").set(g, hap); f(g.getClass(), "lStartingMoney").set(g, mon);
    for (var q : dip.entrySet()) f(d.getClass(), q.getKey()).set(d, q.getValue()); f(pd.getClass(), "lProvinceOwners").set(pd, own); f(ar.getClass(), "lArmies").set(ar, arm); f(co.getClass(), "lProvinces").set(co, cores); f(ev.getClass(), "lEvents").set(ev, evs); set(ev, "iEventsSize", evs.size()); set(g, "iStartingArmyInCapitals", 2750); set(g, "iNeutralArmy", 0);
    write(O.resolve(id), g); write(O.resolve(id + "_D"), d); write(O.resolve(id + "_PD"), pd); write(O.resolve(id + "_A"), ar); write(O.resolve(id + "_C"), co); write(O.resolve("events").resolve(id + "_E"), ev); { Object ws = read(T.resolve(t + "_W")); List keep = new ArrayList(); for (Object q : (List) get(ws, "lWastelandProvincesIDs")) if ((int) own.get((int) q) == 0) keep.add(q); for (Object q : waste) if (!keep.contains(q)) keep.add(q); f(ws.getClass(), "lWastelandProvincesIDs").set(ws, keep); write(O.resolve(id + "_W"), ws); System.out.println("wasteland left " + keep.size()); }
    for (String s : List.of("_HRE")) Files.copy(T.resolve(t + s), O.resolve(id + s), StandardCopyOption.REPLACE_EXISTING);
    Files.writeString(O.resolve(id + "_INFO.json"), "{\n\"Age_of_Civilizations\": \"Data\",\n\"Data_Scenario_Info\": [\n\t{\n\t\t\"Name\": \"1914: The Great War (" + (hist ? "Historical" : "Non-Historical") + ")\",\n\t\t\"Author\": \"Ilúvatar\",\n\t\t\"Wiki\": \"World_War_I\",\n\t\t\"Civs\": " + tags.size() + ",\n\t\t\"Age\": 8,\n\t\t\"Year\": 1914,\n\t\t\"Month\": 1,\n\t\t\"Day\": 1\n\t}\n]\n}"); System.out.println(id + ": " + tags.size() + " countries, " + own.size() + " provinces, " + evs.size() + " events written and read back"); } }
