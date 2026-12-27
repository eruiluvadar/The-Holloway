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

package age.of.civilizations2.jakowski.lukasz.ios;

import age.of.civilizations2.jakowski.lukasz.Start;
import age.of.civilizations2.jakowski.lukasz.LinkHandler;
import com.badlogic.gdx.backends.iosrobovm.IOSApplication;
import com.badlogic.gdx.backends.iosrobovm.IOSApplicationConfiguration;
import org.robovm.apple.foundation.NSAutoreleasePool;
import org.robovm.apple.foundation.NSURL;
import org.robovm.apple.uikit.UIApplication;

public class IOSLauncher extends IOSApplication.Delegate {

    @Override
    protected IOSApplication createApplication() {
        IOSApplicationConfiguration config = new IOSApplicationConfiguration();
        config.orientationLandscape = true;
        config.hdpiMode = com.badlogic.gdx.graphics.glutils.HdpiMode.Pixels;
        config.orientationPortrait = false;
        config.useAccelerometer = false;
        config.useCompass = false;
        config.useHaptics = false;
        config.preventScreenDimming = true;
        config.hideHomeIndicator = true;
        config.screenEdgesDeferringSystemGestures = org.robovm.apple.uikit.UIRectEdge.All;
        return new IOSApplication(new SafeStartListener(new Start(new IOSLinkHandler())), config);
    }

    public static void main(String[] argv) {
        NSAutoreleasePool pool = new NSAutoreleasePool();

        org.robovm.objc.ObjCClass.getByType(SceneDelegate.class);
        UIApplication.main(argv, null, IOSLauncher.class);
        pool.close();
    }

    static class IOSLinkHandler implements LinkHandler {
        @Override
        public void openPage(String url, String fallback) {
            try {
                UIApplication.getSharedApplication().openURL(new NSURL(url), new org.robovm.apple.uikit.UIApplicationOpenURLOptions(), null);
            } catch (Throwable t) {
                System.out.println("could not open " + url + ": " + t);
            }
        }
    }
}
