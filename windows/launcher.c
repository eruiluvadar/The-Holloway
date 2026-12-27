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

#ifndef UNICODE
#define UNICODE
#endif
#include <windows.h>
#include <shellapi.h>
#include <wchar.h>
#include <stdio.h>

enum { PLAY = 101, FULL, SCALE, SAVES, LEAVE };
static WCHAR root[MAX_PATH];
static HWND play, full, size;
static HFONT title, small, text;
static HANDLE game;
static int dpi = 96;

static int px(int v) { return MulDiv(v, dpi, 96); }
static void path(WCHAR *out, const WCHAR *tail) { swprintf(out, MAX_PATH, L"%ls\\%ls", root, tail); }

static void fail(HWND w, const WCHAR *what) {
    WCHAR m[600];
    swprintf(m, 600, L"%ls\n\nUnpack the whole folder first, then start The Holloway.exe from inside it.", what);
    MessageBoxW(w, m, L"The Holloway", MB_ICONERROR);
}

static void remember(void) {
    WCHAR f[MAX_PATH], v[8];
    path(f, L"launcher.ini");
    WritePrivateProfileStringW(L"launcher", L"full", SendMessageW(full, BM_GETCHECK, 0, 0) == BST_CHECKED ? L"1" : L"0", f);
    swprintf(v, 8, L"%d", (int) SendMessageW(size, CB_GETCURSEL, 0, 0));
    WritePrivateProfileStringW(L"launcher", L"size", v, f);
}

static void start(HWND w) {
    WCHAR java[MAX_PATH], dir[MAX_PATH], log[MAX_PATH], cmd[4096];
    path(java, L"java\\bin\\javaw.exe");
    path(dir, L"game");
    path(log, L"last_run.log");
    if (GetFileAttributesW(java) == INVALID_FILE_ATTRIBUTES) { fail(w, L"The java folder is missing."); return; }
    if (GetFileAttributesW(dir) == INVALID_FILE_ATTRIBUTES) { fail(w, L"The game folder is missing."); return; }
    remember();
    swprintf(cmd, 4096, L"\"%ls\" --enable-native-access=ALL-UNNAMED --add-opens java.base/java.lang=ALL-UNNAMED -Xmx1500m -XX:+UseSerialGC -XX:+UseCompactObjectHeaders -XX:MinHeapFreeRatio=10 -XX:MaxHeapFreeRatio=25 -Dholloway.full=%ls -Dholloway.ui=%d -cp \"..\\engine\\a-engine.jar;..\\engine\\b-patch.jar;..\\engine\\c-shim.jar;..\\engine\\d-game.jar;..\\engine\\lib\\*\" age.of.civilizations2.jakowski.lukasz.Native",
        java, SendMessageW(full, BM_GETCHECK, 0, 0) == BST_CHECKED ? L"true" : L"false", (int) SendMessageW(size, CB_GETCURSEL, 0, 0));
    SECURITY_ATTRIBUTES sa = { sizeof sa, NULL, TRUE };
    HANDLE out = CreateFileW(log, GENERIC_WRITE, FILE_SHARE_READ, &sa, CREATE_ALWAYS, FILE_ATTRIBUTE_NORMAL, NULL);
    STARTUPINFOW si = { sizeof si };
    PROCESS_INFORMATION pi;
    si.dwFlags = STARTF_USESTDHANDLES;
    si.hStdOutput = si.hStdError = out;
    BOOL ok = CreateProcessW(java, cmd, NULL, NULL, TRUE, CREATE_NO_WINDOW, NULL, dir, &si, &pi);
    if (out != INVALID_HANDLE_VALUE) CloseHandle(out);
    if (!ok) { fail(w, L"The game could not be started."); return; }
    CloseHandle(pi.hThread);
    game = pi.hProcess;
    EnableWindow(play, FALSE);
    SetWindowTextW(play, L"Starting...");
    SetTimer(w, 1, 1000, NULL);
}

static HWND add(HWND w, const WCHAR *cls, const WCHAR *t, DWORD style, int x, int y, int cx, int cy, int id) {
    HWND c = CreateWindowExW(0, cls, t, WS_CHILD | WS_VISIBLE | WS_TABSTOP | style, px(x), px(y), px(cx), px(cy), w, (HMENU) (INT_PTR) id, GetModuleHandleW(NULL), NULL);
    SendMessageW(c, WM_SETFONT, (WPARAM) text, TRUE);
    return c;
}

static LRESULT CALLBACK proc(HWND w, UINT m, WPARAM a, LPARAM b) {
    static int waited;
    switch (m) {
    case WM_CREATE: {
        WCHAR f[MAX_PATH];
        const WCHAR *sizes[] = { L"Interface: automatic", L"Interface: small", L"Interface: medium", L"Interface: large", L"Interface: larger", L"Interface: largest" };
        title = CreateFontW(-px(40), 0, 0, 0, FW_SEMIBOLD, 0, 0, 0, DEFAULT_CHARSET, 0, 0, CLEARTYPE_QUALITY, 0, L"Georgia");
        small = CreateFontW(-px(15), 0, 0, 0, FW_NORMAL, 0, 0, 0, DEFAULT_CHARSET, 0, 0, CLEARTYPE_QUALITY, 0, L"Georgia");
        text = CreateFontW(-px(14), 0, 0, 0, FW_NORMAL, 0, 0, 0, DEFAULT_CHARSET, 0, 0, CLEARTYPE_QUALITY, 0, L"Segoe UI");
        play = add(w, L"BUTTON", L"Play", BS_DEFPUSHBUTTON, 40, 150, 200, 44, PLAY);
        add(w, L"BUTTON", L"Saved games", 0, 40, 206, 200, 32, SAVES);
        add(w, L"BUTTON", L"Quit", 0, 40, 248, 200, 32, LEAVE);
        full = add(w, L"BUTTON", L"Full screen", BS_AUTOCHECKBOX, 280, 160, 200, 24, FULL);
        size = add(w, L"COMBOBOX", L"", CBS_DROPDOWNLIST | WS_VSCROLL, 280, 206, 200, 220, SCALE);
        for (int i = 0; i < 6; i++) SendMessageW(size, CB_ADDSTRING, 0, (LPARAM) sizes[i]);
        path(f, L"launcher.ini");
        SendMessageW(size, CB_SETCURSEL, GetPrivateProfileIntW(L"launcher", L"size", 0, f), 0);
        SendMessageW(full, BM_SETCHECK, GetPrivateProfileIntW(L"launcher", L"full", 0, f) ? BST_CHECKED : BST_UNCHECKED, 0);
        SetFocus(play);
        return 0;
    }
    case WM_CTLCOLORSTATIC:
        SetTextColor((HDC) a, RGB(232, 224, 204));
        SetBkColor((HDC) a, RGB(24, 32, 42));
        SetDCBrushColor((HDC) a, RGB(24, 32, 42));
        return (LRESULT) GetStockObject(DC_BRUSH);
    case WM_PAINT: {
        PAINTSTRUCT p;
        HDC d = BeginPaint(w, &p);
        RECT r = { px(40), px(34), px(500), px(60) }, t = { px(38), px(56), px(500), px(116) };
        SetBkMode(d, TRANSPARENT);
        SetTextColor(d, RGB(196, 164, 104));
        SelectObject(d, small);
        DrawTextW(d, L"Il\x00FAvatar presents", -1, &r, DT_LEFT | DT_SINGLELINE);
        SetTextColor(d, RGB(240, 234, 216));
        SelectObject(d, title);
        DrawTextW(d, L"The Holloway", -1, &t, DT_LEFT | DT_SINGLELINE);
        EndPaint(w, &p);
        return 0;
    }
    case WM_COMMAND:
        if (LOWORD(a) == PLAY || LOWORD(a) == IDOK) { waited = 0; if (!game) start(w); }
        else if (LOWORD(a) == SAVES) { WCHAR f[MAX_PATH]; path(f, L"game\\saves"); CreateDirectoryW(f, NULL); ShellExecuteW(w, L"open", f, NULL, NULL, SW_SHOWNORMAL); }
        else if (LOWORD(a) == LEAVE || LOWORD(a) == IDCANCEL) { remember(); DestroyWindow(w); }
        return 0;
    case WM_TIMER: {
        DWORD code = 0;
        GetExitCodeProcess(game, &code);
        if (code == STILL_ACTIVE) { if (++waited == 6) ShowWindow(w, SW_HIDE); return 0; }
        KillTimer(w, 1);
        CloseHandle(game);
        game = NULL;
        SetWindowTextW(play, L"Play");
        EnableWindow(play, TRUE);
        ShowWindow(w, SW_SHOW);
        if (code) MessageBoxW(w, L"The game stopped because of an error. The file last_run.log, next to this launcher, says why.", L"The Holloway", MB_ICONWARNING);
        return 0;
    }
    case WM_CLOSE: remember(); DestroyWindow(w); return 0;
    case WM_DESTROY: PostQuitMessage(0); return 0;
    }
    return DefWindowProcW(w, m, a, b);
}

int WINAPI WinMain(HINSTANCE h, HINSTANCE o, LPSTR c, int show) {
    (void) o; (void) c;
    GetModuleFileNameW(NULL, root, MAX_PATH);
    *wcsrchr(root, L'\\') = 0;
    HDC s = GetDC(NULL);
    dpi = GetDeviceCaps(s, LOGPIXELSX);
    ReleaseDC(NULL, s);
    WNDCLASSW k = { 0 };
    k.lpfnWndProc = proc;
    k.hInstance = h;
    k.lpszClassName = L"TheHolloway";
    k.hIcon = LoadIconW(h, MAKEINTRESOURCEW(1));
    k.hCursor = LoadCursorW(NULL, IDC_ARROW);
    k.hbrBackground = CreateSolidBrush(RGB(24, 32, 42));
    RegisterClassW(&k);
    RECT r = { 0, 0, px(540), px(320) };
    DWORD style = WS_OVERLAPPED | WS_CAPTION | WS_SYSMENU | WS_MINIMIZEBOX;
    AdjustWindowRect(&r, style, FALSE);
    int x = (GetSystemMetrics(SM_CXSCREEN) - (r.right - r.left)) / 2, y = (GetSystemMetrics(SM_CYSCREEN) - (r.bottom - r.top)) / 2;
    HWND w = CreateWindowExW(0, k.lpszClassName, L"The Holloway", style, x, y, r.right - r.left, r.bottom - r.top, NULL, NULL, h, NULL);
    ShowWindow(w, show);
    MSG m;
    while (GetMessageW(&m, NULL, 0, 0) > 0) if (!IsDialogMessageW(w, &m)) { TranslateMessage(&m); DispatchMessageW(&m); }
    return 0;
}
