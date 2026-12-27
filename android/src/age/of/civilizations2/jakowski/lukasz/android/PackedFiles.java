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

package age.of.civilizations2.jakowski.lukasz.android;

import android.content.ContextWrapper;
import android.content.res.AssetManager;
import com.badlogic.gdx.Files;
import com.badlogic.gdx.backends.android.DefaultAndroidFiles;
import com.badlogic.gdx.files.FileHandle;
import com.badlogic.gdx.utils.GdxRuntimeException;
import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.TreeSet;
import java.util.zip.ZipEntry;
import java.util.zip.ZipFile;

final class PackedFiles extends DefaultAndroidFiles {
    private static final String ROOT = "map/Earth/data";
    private final ZipFile zip;
    private final Map<String, TreeSet<String>> folders = new HashMap<>();

    PackedFiles(AssetManager assets, ContextWrapper context, long version) {
        super(assets, context, true);
        File f = new File(context.getNoBackupFilesDir(), "map-" + version + ".zip");
        try {
            if (!f.exists()) {
                File[] old = context.getNoBackupFilesDir().listFiles();
                if (old != null) for (File o : old) if (o.getName().startsWith("map-")) o.delete();
                File part = new File(f.getPath() + ".part");
                byte[] b = new byte[1 << 20];
                try (InputStream in = assets.open("map.pack", AssetManager.ACCESS_STREAMING); OutputStream out = new FileOutputStream(part)) {
                    for (int n; (n = in.read(b)) > 0; ) out.write(b, 0, n);
                }
                if (!part.renameTo(f)) throw new IOException("the map could not be saved");
            }
            zip = new ZipFile(f);
        } catch (IOException e) {
            throw new GdxRuntimeException("The map could not be opened. Is there enough free space?", e);
        }
        for (java.util.Enumeration<? extends ZipEntry> e = zip.entries(); e.hasMoreElements(); ) {
            String p = e.nextElement().getName();
            for (int k = p.lastIndexOf('/'); k > 0; k = p.lastIndexOf('/', k - 1)) {
                TreeSet<String> s = folders.get(p.substring(0, k));
                boolean known = s != null;
                if (!known) folders.put(p.substring(0, k), s = new TreeSet<>());
                int end = p.indexOf('/', k + 1);
                s.add(end < 0 ? p.substring(k + 1) : p.substring(k + 1, end));
                if (known) break;
            }
        }
    }

    private static String clean(String p) {
        p = p.replace('\\', '/').replaceAll("/{2,}", "/");
        return p.endsWith("/") ? p.substring(0, p.length() - 1) : p;
    }

    private static boolean packed(String p) { return p.equals(ROOT) || p.startsWith(ROOT + "/"); }

    @Override
    public FileHandle internal(String path) {
        String p = clean(path);
        return packed(p) ? new Packed(p) : super.internal(path);
    }

    @Override
    public FileHandle getFileHandle(String path, Files.FileType type) {
        return type == Files.FileType.Internal ? internal(path) : super.getFileHandle(path, type);
    }

    private final class Packed extends FileHandle {
        private final String path;

        Packed(String path) {
            super(path, Files.FileType.Internal);
            this.path = path;
        }

        @Override
        public InputStream read() {
            try {
                ZipEntry e = zip.getEntry(path);
                if (e == null) throw new GdxRuntimeException("File not found: " + path);
                return zip.getInputStream(e);
            } catch (IOException e) {
                throw new GdxRuntimeException("Error reading file: " + path, e);
            }
        }

        @Override
        public boolean exists() { return zip.getEntry(path) != null || folders.containsKey(path); }

        @Override
        public boolean isDirectory() { return folders.containsKey(path); }

        @Override
        public long length() {
            ZipEntry e = zip.getEntry(path);
            return e == null ? 0 : e.getSize();
        }

        @Override
        public long lastModified() { return 0; }

        @Override
        public FileHandle child(String name) { return internal(path + "/" + name); }

        @Override
        public FileHandle parent() { return internal(path.substring(0, path.lastIndexOf('/'))); }

        @Override
        public FileHandle sibling(String name) { return parent().child(name); }

        @Override
        public FileHandle[] list() {
            TreeSet<String> s = folders.get(path);
            if (s == null) return new FileHandle[0];
            List<FileHandle> l = new ArrayList<>();
            for (String n : s) l.add(child(n));
            return l.toArray(new FileHandle[0]);
        }
    }
}
