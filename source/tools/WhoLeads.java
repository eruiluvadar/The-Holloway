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

import java.io.*; import java.util.*;

public class WhoLeads { public static void main(String[] a) throws Exception { Map<String, String> best = new HashMap<>(); Map<String, Integer> yr = new HashMap<>(); List<String> tags = Arrays.asList(a[1].split(",")); StringBuilder ott = new StringBuilder();
  for (File f : new File(a[0]).listFiles()) { Object o; try { o = BuildScenario.read(f.toPath()); } catch (Exception e) { continue; } Object l = BuildScenario.get(o, "leaderOfCiv"); int y = (int) BuildScenario.get(l, "Year"); for (Object c : (List<?>) BuildScenario.get(o, "sCivs")) { if (("" + c).startsWith("tur")) ott.append(BuildScenario.get(l, "sName")).append(' ').append(y).append(' ').append(c).append("; "); for (String t : tags) if (t.equals(c) || t.split("_")[0].equals(c)) if (y <= 1914 && y >= yr.getOrDefault(t, -99999)) { if (y == yr.getOrDefault(t, -99999) && best.get(t).startsWith("ww1_")) continue; yr.put(t, y); best.put(t, f.getName() + "=" + BuildScenario.get(l, "sName")); } } }
  int bad = 0; for (String t : tags) if (best.get(t) == null || !best.get(t).startsWith("ww1_")) { System.out.println("WRONG " + t + " -> " + best.get(t) + " " + yr.get(t)); bad++; } System.out.println("countries " + tags.size() + ", wrong leader " + bad + "\nTurkey's list: " + ott); } }
