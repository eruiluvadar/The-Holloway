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

import com.badlogic.gdx.Gdx;
import com.badlogic.gdx.backends.iosrobovm.IOSApplication;
import org.robovm.apple.uikit.UIApplication;
import org.robovm.apple.uikit.UIScene;
import org.robovm.apple.uikit.UISceneConnectionOptions;
import org.robovm.apple.uikit.UISceneSession;
import org.robovm.apple.uikit.UIWindow;
import org.robovm.apple.uikit.UIWindowScene;
import org.robovm.apple.uikit.UIWindowSceneDelegateAdapter;
import org.robovm.objc.annotation.CustomClass;

@CustomClass("HollowaySceneDelegate")
public class SceneDelegate extends UIWindowSceneDelegateAdapter {

    private static IOSApplication.Delegate appDelegate() {
        return (IOSApplication.Delegate) UIApplication.getSharedApplication().getDelegate();
    }

    @Override
    public void willConnect(UIScene scene, UISceneSession session, UISceneConnectionOptions options) {
        if (!(scene instanceof UIWindowScene) || !(Gdx.app instanceof IOSApplication)) return;
        UIWindow window = ((IOSApplication) Gdx.app).getUIWindow();
        if (window == null) return;
        window.setWindowScene((UIWindowScene) scene);
        window.makeKeyAndVisible();
    }

    @Override
    public UIWindow getWindow() {
        return Gdx.app instanceof IOSApplication ? ((IOSApplication) Gdx.app).getUIWindow() : null;
    }

    @Override
    public void setWindow(UIWindow window) {

    }

    @Override
    public void sceneDidBecomeActive(UIScene scene) {
        appDelegate().didBecomeActive(UIApplication.getSharedApplication());
    }

    @Override
    public void sceneWillResignActive(UIScene scene) {
        appDelegate().willResignActive(UIApplication.getSharedApplication());
    }

    @Override
    public void sceneWillEnterForeground(UIScene scene) {
        appDelegate().willEnterForeground(UIApplication.getSharedApplication());
    }
}
