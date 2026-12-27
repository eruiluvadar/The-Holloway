# The Holloway

A 1914 to 1923 scenario mod by Ilúvatar. It is a submod of USGW 0.7.2 for Age of History 2.

- Two scenarios, Historical and Non-Historical
- 2,290 events with pictures, from the July Crisis to the Russian Civil War and the Turkish War of Independence
- 4,618 provinces, with new ones in Siberia and the Middle East
- 1914 borders, rulers, armies and economies

## Download

Ready versions are on the [Releases](https://github.com/eruiluvadar/The-Holloway/releases) page:

- **Mac with an Apple chip:** unzip and open the app. The first time, macOS blocks it: open System Settings > Privacy & Security and choose Open Anyway
- **Windows:** unzip the whole folder and open `The Holloway.exe`
- **Android phones and tablets:** open the apk and allow the install
- **iPhone and iPad:** the ipa is unsigned, so sign it with your own tool before installing

## Build it yourself

You need your own copy of USGW 0.7.2. The files the mod changes are stored here as small differences that only work together with that copy.

1. Get the [Holloway Engine](https://github.com/eruiluvadar/Holloway-Engine).
2. Make the game folder. Your USGW copy is not changed.

   ```
   python3 install.py "/path/to/USGW 0.7.2" "/path/for/the new folder"
   ```
3. Follow the engine's readme to play or to build a version for your device.

## Versions

Each script builds from your own copy.

| Version | Script | Needs |
|---|---|---|
| Mac (Apple chip) | `build_app.sh` in the engine | Java 25 or newer |
| Windows | `windows/build.sh` | mingw-w64 |
| Android phones and tablets | `android/build.sh` | Java 25 or newer |
| iPhone and iPad | `ios/build.sh` | Xcode, ffmpeg |

The iOS script makes an unsigned ipa, so it has to be signed before it can be installed.

For Android and iOS, run `phone.sh` in the engine folder first.

## Folders

| Folder | What is in it |
|---|---|
| `files` | Everything made for this mod: scenarios, events, pictures, new provinces |
| `changes` | Differences to USGW files |
| `source` | Event texts and the scripts that build the scenarios |
| `windows`, `android`, `ios` | One folder for each version |

## Licence

The code and the mod's own texts are under the GNU General Public License v3, see [LICENSE](LICENSE). Pictures keep their own licences, listed in [CREDITS.md](CREDITS.md).
