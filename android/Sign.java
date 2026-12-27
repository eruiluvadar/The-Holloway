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

import com.android.apksig.ApkSigner;
import java.io.File;
import java.io.FileInputStream;
import java.nio.file.Files;
import java.nio.file.Path;
import java.security.KeyStore;
import java.security.PrivateKey;
import java.security.cert.X509Certificate;
import java.util.List;

public class Sign {
    public static void main(String[] a) throws Exception {
        char[] password = Files.readString(Path.of(a[1])).trim().toCharArray();
        KeyStore k = KeyStore.getInstance("PKCS12");
        try (FileInputStream in = new FileInputStream(a[0])) {
            k.load(in, password);
        }
        ApkSigner.SignerConfig s = new ApkSigner.SignerConfig.Builder("holloway", (PrivateKey) k.getKey("holloway", password), List.of((X509Certificate) k.getCertificate("holloway"))).build();
        new ApkSigner.Builder(List.of(s)).setInputApk(new File(a[2])).setOutputApk(new File(a[3])).setMinSdkVersion(26).setV1SigningEnabled(false).setV2SigningEnabled(true).setV3SigningEnabled(true).build().sign();
    }
}
