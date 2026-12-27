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

import com.badlogic.gdx.ApplicationListener;
import com.badlogic.gdx.Gdx;

final class SafeStartListener implements ApplicationListener {
    private final ApplicationListener game;
    private boolean created;

    SafeStartListener(ApplicationListener game) {
        this.game = game;
    }

    @Override
    public void create() {
        tryCreate();
    }

    private void tryCreate() {
        if (created) return;
        int w = Gdx.graphics.getWidth(), h = Gdx.graphics.getHeight();
        if (w <= 0 || h <= 0 || w < h) return;
        game.create();
        created = true;
        game.resize(w, h);
    }

    @Override
    public void resize(int width, int height) {
        if (created) game.resize(width, height);
        else tryCreate();
    }

    @Override
    public void render() {
        if (!created) tryCreate();
        if (created) game.render();
    }

    @Override
    public void pause() {
        if (created) game.pause();
    }

    @Override
    public void resume() {
        if (created) game.resume();
    }

    @Override
    public void dispose() {
        if (created) game.dispose();
    }
}
