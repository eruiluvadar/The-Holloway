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

import java.nio.file.*; import java.util.*;
public class MakeLeaders { public static void main(String[] a) throws Exception { for (String l : Files.readAllLines(Path.of(a[0]))) { String[] x = l.split("\t"); Object o = BuildScenario.make("Leader_GameData"), p = BuildScenario.make("LeaderOfCiv_GameData"); BuildScenario.set(p, "sTag", x[0]); BuildScenario.set(p, "sName", x[1]); BuildScenario.set(p, "sImage", x[2]); BuildScenario.set(p, "sWiki", ""); BuildScenario.set(p, "Year", x[3]); BuildScenario.set(p, "Month", "1"); BuildScenario.set(p, "Day", "1"); BuildScenario.set(o, "leaderOfCiv", p); BuildScenario.f(o.getClass(), "sCivs").set(o, new ArrayList<>(List.of(("w:" + x[4])))); BuildScenario.write(Path.of(a[1], x[0]), o); } } }
