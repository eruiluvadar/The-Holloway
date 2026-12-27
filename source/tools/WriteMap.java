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

@SuppressWarnings({"unchecked", "rawtypes"}) public class WriteMap {
  static Object read(Path p) throws Exception { try (ObjectInputStream i = new ObjectInputStream(new BufferedInputStream(Files.newInputStream(p)))) { return i.readObject(); } }
  static void write(Path p, Object o) throws Exception { try (ObjectOutputStream s = new ObjectOutputStream(new BufferedOutputStream(Files.newOutputStream(p)))) { s.writeObject(o); } }
  static Field f(Object o, String n) throws Exception { for (Class<?> c = o.getClass(); c != null; c = c.getSuperclass()) try { Field x = c.getDeclaredField(n); x.setAccessible(true); return x; } catch (NoSuchFieldException e) { } throw new NoSuchFieldException(o.getClass() + "." + n); }
  static List ints(String s) { List l = new ArrayList(); if (!s.isEmpty()) for (String q : s.split(",")) l.add(Integer.parseInt(q)); return l; }
  static List shorts(String s) { List l = new ArrayList(); for (Object q : ints(s)) l.add(((Integer) q).shortValue()); return l; }
  static Map<Integer, List<Integer>> kids = new TreeMap<>(); static int total, old, lists;
  static void grow(Object o, IdentityHashMap<Object, Boolean> seen) throws Exception { if (o == null || seen.put(o, true) != null) return; if (o instanceof List l) { for (Object x : new ArrayList(l)) if (x != null && x.getClass().getName().contains("lukasz")) grow(x, seen); return; }
    String n = o.getClass().getSimpleName(); if (!o.getClass().getName().contains("lukasz") || o.getClass().isEnum() || n.equals("Event_Outcome_AddArmy") || n.equals("Event_Conditions_OccupyProvinces")) return;
    for (Class<?> c = o.getClass(); c != Object.class; c = c.getSuperclass()) for (Field q : c.getDeclaredFields()) { if (Modifier.isStatic(q.getModifiers()) || q.getType().isPrimitive()) continue; q.setAccessible(true); Object v = q.get(o); if (v instanceof List l && (q.getName().startsWith("lProvinces") || q.getName().equals("lWastelandProvincesIDs")) && !l.isEmpty() && l.get(0) instanceof Integer) { Set<Integer> have = new HashSet<>(l); List add = new ArrayList(); for (var e : kids.entrySet()) if (have.contains(e.getKey())) for (int d : e.getValue()) if (!have.contains(d)) add.add(d); if (!add.isEmpty()) { l = new ArrayList(l); l.addAll(add); q.set(o, l); lists++; } } else grow(v, seen); } }
  public static void main(String[] a) throws Exception {
    Path src = Path.of(a[0]), dst = Path.of(a[1]), before = Path.of(a[3]), map = Path.of(a[4]); old = Integer.parseInt(a[5]); int made = 0; total = old;
    for (String line : Files.readAllLines(Path.of(a[2]))) { String[] x = line.split("\t", -1); int d = Integer.parseInt(x[0]), par = Integer.parseInt(x[1]); if (d >= old) { kids.computeIfAbsent(par, k -> new ArrayList<>()).add(d); total = Math.max(total, d + 1); }
      Object o = read(src.resolve("" + par)); boolean split = x[8].equals("1"); if (split) { f(o, "lPointsX").set(o, shorts(x[2])); f(o, "lPointsY").set(o, shorts(x[3])); f(o, "iLevelOfPort").set(o, Integer.parseInt(x[4])); Object in = f(o, "provinceInfo").get(o); f(in, "iShiftX").set(in, 0); f(in, "iShiftY").set(in, 0); if (d >= old) { f(o, "iPort_ShiftX").set(o, 0); f(o, "iPort_ShiftY").set(o, 0); } }
      f(o, "lNeighboringProvinces").set(o, shorts(x[5])); f(o, "lNeighboringSeaProvinces").set(o, shorts(x[6])); List bs = new ArrayList(); Class<?> bc = Class.forName("age.of.civilizations2.jakowski.lukasz.Province_Border_GameData");
      if (!x[7].isEmpty()) for (String b : x[7].split(";")) { int k = b.indexOf(':'); Constructor<?> ct = bc.getDeclaredConstructors()[0]; ct.setAccessible(true); Object[] ar = new Object[ct.getParameterCount()]; for (int i = 0; i < ar.length; i++) ar[i] = ct.getParameterTypes()[i] == int.class ? 0 : ct.getParameterTypes()[i] == boolean.class ? false : null; Object q = ct.newInstance(ar); List X = new ArrayList(), Y = new ArrayList(); if (k + 1 < b.length()) for (String p : b.substring(k + 1).split(",")) { String[] w = p.split(" "); X.add(Short.parseShort(w[0])); Y.add(Short.parseShort(w[1])); } f(q, "withProvinceID").set(q, Integer.parseInt(b.substring(0, k))); f(q, "lPointsX").set(q, X); f(q, "lPointsY").set(q, Y); bs.add(q); }
      f(o, "lProvinceBorder").set(o, bs.isEmpty() ? null : bs); write(dst.resolve("" + d), o); made++; }
    System.out.println("province files " + made + ", total now " + total);
    try (var st = Files.list(before.resolve("scenarios"))) { for (Path s : (Iterable<Path>) st.sorted()::iterator) { String id = s.getFileName().toString(); if (!Files.isDirectory(s) || id.startsWith("ww1_")) continue; Path out = map.resolve("scenarios").resolve(id); lists = 0; Object pd = read(s.resolve(id + "_PD")); List own = new ArrayList((List) f(pd, "lProvinceOwners").get(pd)); int was = own.size(); while (own.size() < total) own.add(0); for (var e : kids.entrySet()) for (int d : e.getValue()) own.set(d, own.get(e.getKey())); f(pd, "lProvinceOwners").set(pd, own); write(out.resolve(id + "_PD"), pd);
        Object co = read(s.resolve(id + "_C")); List L = new ArrayList((List) f(co, "lProvinces").get(co)); int extra = 0; for (Object q : new ArrayList(L)) { int p = (int) f(q, "iProvinceID").get(q); for (int d : kids.getOrDefault(p, List.of())) { ByteArrayOutputStream bo = new ByteArrayOutputStream(); new ObjectOutputStream(bo).writeObject(q); Object z = new ObjectInputStream(new ByteArrayInputStream(bo.toByteArray())).readObject(); f(z, "iProvinceID").set(z, d); L.add(z); extra++; } } f(co, "lProvinces").set(co, L); write(out.resolve(id + "_C"), co);
        for (String t : List.of(id + "_W", "events/" + id + "_E")) if (Files.exists(s.resolve(t))) { Object w = read(s.resolve(t)); grow(w, new IdentityHashMap<>()); write(out.resolve(t), w); } System.out.println(id + ": owners " + was + " -> " + own.size() + ", extra cores " + extra + ", province lists extended " + lists); } }
    for (String dir : List.of("formable_civs", "wasteland_maps")) { lists = 0; Path to = dir.equals("formable_civs") ? map.resolve(dir) : map.resolve("data").resolve(dir); try (var st = Files.list(before.resolve(dir))) { for (Path p : (Iterable<Path>) st::iterator) try { Object o = read(p); grow(o, new IdentityHashMap<>()); write(to.resolve(p.getFileName()), o); } catch (StreamCorruptedException | EOFException e) { } } System.out.println(dir + ": lists extended " + lists); } } }
