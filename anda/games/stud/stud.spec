%global appid io.github.catpieleaf.Stud

%global debug_package %{nil}

Name:           stud
Version:        2.1.6
Release:        1%{?dist}
Summary:        Play and create games on Roblox

License:        AGPL-3.0-or-later
URL:            https://github.com/CatPieLeaf/Stud
Source0:        %{url}/releases/download/%{version}/stud-%{version}-x86_64.tar.zst
Packager:       CatPieLeaf <catpieleaf@proton.me>

ExclusiveArch:  x86_64

BuildRequires:  anda-srpm-macros
BuildRequires:  zstd

Requires:       hicolor-icon-theme
Requires:       SDL3 >= 3.4.0
Requires:       libvulkan.so.1()(64bit)
Requires:       libcrypto.so.3()(64bit)
Requires:       libsecret-1.so.0()(64bit)
Requires:       libKF6WindowSystem.so.6()(64bit)
Requires:       libLayerShellQtInterface.so.6()(64bit)
Requires:       (libavcodec-free or ffmpeg-libs)
Requires:       (libavutil-free or ffmpeg-libs)
Requires:       gamemode
Recommends:     hwdata
Recommends:     wl-clipboard
Suggests:       mangohud
Requires:       wpewebkit

Provides:       bundled(rosemary)
Provides:       bundled(fidelityfx-fsr1)
Provides:       bundled(snapdragon-gsr)
Provides:       bundled(mpv-prescalers)
Provides:       bundled(miniz)
Provides:       bundled(mimalloc)

%description
Stud runs the real, unmodified Roblox macOS client on your Linux desktop, in
its own window, with your mouse and keyboard, through Rosemary. No virtual
machine, no emulator.

It downloads and updates the client from Roblox's own servers before each
launch, and runs Roblox Studio too. Links from a browser open straight into
the experience. FastFlags, customizations, Discord Rich Presence with a join
button, game history and an optional note of the server's country come with
it.

Roblox is not included: Stud downloads it from Roblox's own servers, and
Roblox remains subject to its own terms. Stud is an independent project, not
affiliated with, endorsed by or approved by Roblox Corporation.

%prep
%autosetup -c -n %{name}-%{version}

%build

%install
cp -a usr %{buildroot}/

%files
%license %{_datadir}/licenses/%{name}/
%doc %{_datadir}/doc/%{name}/README.md
%doc %{_datadir}/doc/%{name}/copyright
%{_bindir}/%{name}
%{_libexecdir}/%{name}/
%{_datadir}/applications/%{appid}*.desktop
%{_metainfodir}/%{appid}.metainfo.xml
%{_datadir}/mime/packages/%{appid}.xml
%{_datadir}/icons/hicolor/*/apps/%{appid}*.png
%{_mandir}/man1/%{name}.1*

%changelog
* Mon Dec 28 2026 CatPieLeaf <catpieleaf@proton.me> - 2.1.5-2
- Require LayerShellQt, which Stud links against

* Mon Dec 28 2026 CatPieLeaf <catpieleaf@proton.me> - 2.1.5-1
- New: themes. Make your own with colours, gradients, icons, backgrounds and window borders, or install one somebody shared
- New: 13 welcome screens, 11 loading screens and 6 Settings layouts
- New: Roblox's notifications show on the desktop while you're in another window
- New: Keymapping, to make a key, mouse button or controller button act as another in Roblox
- New: Roblox and Studio can be open at the same time
- New: Roblox's screenshots go to Pictures/Roblox, or a folder you choose
- New: snow falls over Stud's background for Christmas. You can turn it off in Themes
- Changed: Roblox's shaders are prepared while it loads, once per update, so there's less of that while you play
- Fixed: Roblox's Maximum Frame Rate was empty in its menu, and a limit above the screen's rate did nothing with VSync
- Fixed: holding Ctrl to run didn't work while moving left
- Fixed: a crash around the login screen (#84)
- Fixed: on OpenGL, textures were broken and lights only reached a short way
- Fixed: Gentoo's packages couldn't be installed

* Thu Dec 24 2026 CatPieLeaf <catpieleaf@proton.me> - 2.1.4-1
- Fixed: opening the Servers page froze Roblox on some NVIDIA GPUs
- Fixed: on AZERTY keyboards, holding Ctrl while strafing left quit Roblox (#82)
- Fixed: Studio crashed after inserting a model from the Toolbox (#80)
- Fixed: Studio's dropdowns couldn't be clicked (#77)
- Fixed: going into first person during or just after a right-click drag turned the camera
- Fixed: on X11, the cursor could wander and snap back while dragging the camera
- Fixed: voice chat could stay delayed after a single hiccup in the microphone's audio
- Fixed: A and B, and X and Y, were swapped on Switch Pro controllers and paired Joy-Cons
- Fixed: letters typed quickly in chat could go missing
- Fixed: a frame rate limit chosen in Roblox's menu was lost after changing the renderer, presentation or frame generation in Settings
- Fixed: an NVIDIA GPU on nouveau was refused with "Couldn't find the NVIDIA Vulkan driver" (#78)
- New: Render resolution works on OpenGL too
- New: when Stud is already running, it can close that one and reopen in a new session
- Changed: fast shader blending is on by default
- Changed: importing settings shows any launch wrapper and environment variables in the file, and asks before taking them

* Fri Dec 18 2026 CatPieLeaf <catpieleaf@proton.me> - 2.1.3-1
- Fixed: Roblox 0.751 crashed about a second after joining a game (#74)
- Fixed: web pages like the Servers tab, sign-in checks and Studio's Toolbox stayed black or frozen on some NVIDIA GPUs (#66, #67)
- Fixed: building Stud from source failed when the system's build flags turn on LTO, as makepkg and CachyOS do (#71)
- Fixed: saved logins that span several lines broke in GNOME Keyring (#69)
- Changed: Roblox's main thread hands its GPU work to a thread of its own, for higher frame rates
- Changed: transparent huge pages are off, so Roblox and Studio use less memory and don't stall on a busy system
- Fixed: Studio's panels dock again after being dragged out
- Changed: Settings now sets Roblox's frame rate cap from the presentation mode you save, and launching leaves it alone
- New: Polish translation

* Mon Dec 14 2026 CatPieLeaf <catpieleaf@proton.me> - 2.1.2-1
- Fixed: on keyboards that aren't US, keys like ABNT's ' (inventory) did nothing in Roblox, and Studio's shortcuts sat on the wrong keys on AZERTY (#64)
- Fixed: Studio refused to open with "Maximum studio windows open" (#64)
- Fixed: Stud sometimes signed you out when two Roblox sessions closed together
- Fixed: turning shift lock on while holding right click spun the camera
- New: join a game from a pasted game link, share link or place ID in the Servers tab
- New: German translation
- Changed: Stud's fonts are now Inter and mononoki
- Fixed: the first web page Roblox opened froze the game for a moment
- Fixed: voice chat sent your microphone in bursts
- Fixed: NVIDIA's Vulkan driver was reported missing on NixOS and Flatpak (#63)
- Fixed: choosing a Mesa GPU, including an integrated one, now runs Roblox on that GPU
- Changed: OpenFG puts real frames first, so Roblox keeps more of its own frame rate and generated frames fill the gaps

* Sun Dec 13 2026 CatPieLeaf <catpieleaf@proton.me> - 2.1.1-2
- Require KF6 WindowSystem, which Stud links against

* Sat Dec 12 2026 CatPieLeaf <catpieleaf@proton.me> - 2.1.1-1
- Removed: the Customize page. Roblox's reminder about third-party apps says replacing the client's files breaks its Terms, so Stud no longer does it, and puts back any file an earlier version changed
- Changed: FFlags that aren't on Roblox's allowlist are left out entirely, not just warned about
- New: export your settings and FFlags to one file and import them back, in Settings > Debug
- New: pick Stud's font and its monospaced font from any font on your system
- New: Spanish translation
- New: window corner radius, background overlay, shadow blur and opacity, an outlines switch, a compact title bar with your own button colours, title bar opacity, and the legacy look
- Changed: rounded corners now reach everything: text boxes, lists, dropdowns, menus, sliders and value boxes, and they are smooth
- Fixed: Home's large game cards overlapped when Roblox opened maximized (#60)
- Fixed: with OpenGL on Intel and AMD graphics, terrain, grass and many textures were black
- Changed: game and server history are off until you turn them on
- Fixed: Settings lagged while changing Appearance settings
- Fixed: web pages and Studio's web widgets lagged
- Fixed: Stud crashed when switching the title bar style, or opening Settings

* Thu Dec 10 2026 CatPieLeaf <catpieleaf@proton.me> - 2.1.0-1
- New: Stud is completely redesigned, inspired by Quadra's Grid and Komi Store's Manga themes.
- New: a Themes page: light mode, your own colours or rainbow, a background picture, and blurred, see-through windows
- New: frame generation with MAKO FG or OpenFG, which adds the frames missing between your frame rate and your screen's
- New: you can change the spinning stud's texture, colours, animation, speed and corners
- New: Brazilian Portuguese translation
- New: Gentoo packages, and Nix's on Cachix.
- Changed: less work per frame, mostly on dedicated GPUs
- Changed: the game keeps showing while you resize its window, where the picture used to freeze
- Fixed: the camera stuttered and the mouse lagged behind
- Fixed: mouse and keyboard could stop working for seconds at a time with VSync on
- Fixed: the camera slid when turning with VSync off
- Fixed: the cursor flickered over menus
- Fixed: login, Robux and group pages could lock up on some GPUs
- Fixed: Roblox could quit by itself right after starting
- Fixed: on the Flatpak, signing in to Studio from the browser opened a second Studio instead

* Tue Dec 01 2026 CatPieLeaf <catpieleaf@proton.me> - 2.0.9-1
- Fixed: the slash key on ABNT2 and other layouts, the numpad slash and AltGr+Q didn't open Roblox's chat, and the numpad didn't type into it (#8)
- Fixed: keys could arrive late or go missing while the mouse moved during slow frames (#42, #43)
- Fixed: drags inside games could fail to start (#50)
- Fixed: VSync could hold the game at 20 fps
- Fixed: Roblox Studio's MCP proxy failed to start (#49)
- Fixed: Roblox's web pages stayed blank with the OpenGL renderer
- Fixed: Ctrl+left click reached games as a right click
- Fixed: closing gamescope left Roblox behind
- New: Portuguese, Ukrainian and Russian translations, a language selector, and translations on Weblate
- New: Exit in the tray ends Roblox and its whole session at once
- New: the Settings window remembers its size
- Changed: Stud now lives at github.com/CatPieLeaf/Stud

* Tue Nov 24 2026 CatPieLeaf <catpieleaf@proton.me> - 2.0.8-1
- Fixed: the AppImage crashed when Roblox opened a web page, such as signing in
- Fixed: frames jittered back and forth on older NVIDIA cards under Wayland (#39)
- Changed: environment variables set in Settings now apply to Stud itself too
- New: clicking the logo on the welcome screen shows another quote

* Tue Nov 24 2026 CatPieLeaf <catpieleaf@proton.me> - 2.0.7-1
- Fixed: the AppImage crashed when Roblox opened a web page, such as signing in
- Fixed: frames jittered back and forth on older NVIDIA cards under Wayland (#39)
- Changed: environment variables set in Settings now apply to Stud itself too
- New: clicking the logo on the welcome screen shows another quote

* Mon Nov 23 2026 CatPieLeaf <catpieleaf@proton.me> - 2.0.6-1
- New: the Customizations page is redesigned, with previews and ready-made cursors, avatar backgrounds and emoji fonts
- New: a setting to use jsDelivr's mirror instead of GitHub, and Stud falls back to the other host when one fails
- Changed: smaller downloads for every package
- Changed: the Flatpak sends notifications through the desktop portal and no longer asks for direct access to the notification service
- Changed: the app icons fit Flathub's icon grid
- Fixed: web pages showed no hand over links or i-beams on ext boxes, and text boxes could need several clicks
- Fixed: the upscaler didn't work properly when the render resolution was below 100%%
- Fixed: movement could stop or get stuck while turning the camera with right-click (#42)
- Fixed: a gamescope launch wrapper couldn't start in the Flatpak
- Fixed: folder buttons did nothing in the Flatpak (broken in 2.0.5) and in cpak (#38)
- Fixed: Export logs and other file dialogs froze in cpak
- Fixed: the rpm conflicted with RPM Fusion's FFmpeg (#39)

* Fri Nov 20 2026 CatPieLeaf <catpieleaf@proton.me> - 2.0.5-1
- New: Roblox's sign-in and web pages run on WPE WebKit, replacing QtWebEngine
- New: notifications show as a Mac-style banner inside Roblox while it's fullscreen
- Changed: new installs use the desktop's own title bar by default
- Changed: much smaller packages
- Changed: on Fedora without Terrapkg, the welcome page shows how to add WPE WebKit when it's missing
- Fixed: Settings could save "No GPUs found" as the chosen GPU
- Fixed: the buttons that open folders and links did nothing in the cpak container
- Stud is now on Flathub

* Thu Nov 19 2026 CatPieLeaf <catpieleaf@proton.me> - 2.0.4-1
- Fixed: the GPU setting showed no GPUs on some systems
- Fixed: Alt-Tab away from Roblox brought Roblox straight back to the front
- Fixed: Roblox could crash right after leaving a game

* Thu Nov 19 2026 CatPieLeaf <catpieleaf@proton.me> - 2.0.3-1
- New: classic cursors (2006 and 2013), character sounds and avatar editor background, downloaded from Corestrap
- New: a Code font setting, separate from the game font
- New: your Roblox avatar in Discord Rich Presence, in games and on the home screen
- New: Close Roblox when leaving a game
- New: your Roblox login is kept in your system keyring between sessions
- New: GPUs are listed by name even without Vulkan, so OpenGL players can pick one
- Fixed: a custom font turned Chinese, Japanese and Korean text into empty boxes
- Flatpak: no longer asks for Discord or controller access by default; Settings shows how to allow them
- cpak: the tray's Copy server link works, once cpak has the tray fix

* Tue Nov 17 2026 CatPieLeaf <catpieleaf@proton.me> - 2.0.2-1
- Fixed: Stud didn't start at all on X11 (#36)
- Fixed: a Roblox window behind other windows took over the cursor, and the home screen reacted, just from the mouse passing over it
- Fixed: closing Roblox from the Linux title bar froze it and skipped Roblox's own leave screen
- Fixed: a PlayStation controller pressed every button twice
- Fixed: Roblox could freeze when leaving a game
- New: Roblox's sign-in and Studio's web panels now open inside the Roblox window
- New: a Studio tab in Settings, with Studio's own FastFlags and buttons for its Plugins and Documents folders
- New: Discord Rich Presence for Studio
- New: a Presentation setting with VSync, Adaptive VSync, No VSync without tearing, and No VSync
- New: Ctrl works as Command in Studio, like Studio on Windows
- Faster: Roblox's main thread gets a higher priority, and its memory uses huge pages
- Faster: on AMD X3D CPUs, Roblox runs on the cores with the large cache

* Sun Nov 15 2026 CatPieLeaf <catpieleaf@proton.me> - 2.0.1-1
- Fixed: Roblox could close on its own every time you launched it after logging in
- Fixed: Discord Rich Presence switched to "In the Roblox app" after a game teleported you, for example into a lobby
- New: a Debug page in Settings, to export logs, copy system info, repair Roblox and clear Stud's data
- When Roblox puts your account on a test channel, Stud now installs that channel's build
- When Roblox closes before its window opens, Stud now says so instead of closing silently

* Sun Nov 15 2026 CatPieLeaf <catpieleaf@proton.me> - 2.0.0-1
- Stud now runs the real Roblox macOS desktop client on Rosemary, instead of the Android app
- No more APKs: Stud downloads Roblox from Roblox's own servers and keeps it up to date before every launch
- Stud now has a welcome screen, offering to choose between Roblox Studio and Roblox Player
- .rbxl and .rbxlx place files open straight in Studio
- Customizations: textures, sounds, fonts and cursors, plus import from Corestrap, Fishstrap and Froststrap
- FastFlags: profiles, presets, and a warning for non whitelisted fflags.
- Roblox's own settings (volume, sensitivity, camera...) editable from Stud
- Server history: see where each server was, and rejoin it
- Launch wrapper and environment variables, for gamescope, prime-run and the like
- The AppImage now updates itself
- Updating from 1.x frees gigabytes: the Android engine, APK and caches are removed, and your settings, FFlags, customizations and logs are kept

* Sun Nov 08 2026 CatPieLeaf <catpieleaf@proton.me> - 1.2.14-1
- Fixed: Stud froze for about 8 seconds at every launch, on every GPU
- Fixed: voice chat stayed on "connecting" forever, or timed out saying it couldn't use the microphone
- Fixed: Roblox could make every other application's sound crackle or clip
- Improved: faster loading on AMD GPUs
- Improved: many more controllers are recognised and mapped correctly

* Fri Nov 06 2026 CatPieLeaf <catpieleaf@proton.me> - 1.2.13-1
- Fixed: Windows Graphical Parity turned off without saying so when your APK was older than the Windows client
- Changed: the README now points to Uptodown and APKMirror for getting an APK

* Fri Nov 06 2026 CatPieLeaf <catpieleaf@proton.me> - 1.2.12-1
- Fixed: Plastic surfaces in Windows Graphical Parity could break up into big flat triangles, and looked wrong up close
- New: Stud reopens the way you left it: windowed, maximized or fullscreen, at the same size
- New: Roblox's own Fullscreen option in the in-game menu now works
- F11 and the in-game Fullscreen option now stay in step
- Better: Windows Graphical Parity looks closer to Windows
- Better: Stud no longer runs with limits meant for phones

* Thu Nov 05 2026 CatPieLeaf <catpieleaf@proton.me> - 1.2.11-1
- Fixed: the game could look blurry in a window on a scaled display (125%%, 130%%...)
- Fixed: Discord Rich Presence didn't show if Equibop, Vesktop or Discord opened or restarted after Stud
- Voice chat: Stud now gives Roblox what it needs for the microphone and calls
- Fixed: failed launches that left an empty window, or an invisible Stud running forever
- Fixed: saving Settings could reset settings you'd edited by hand
- Fixed: the pointer could stay trapped in the window after Alt-Tab or leaving a game
- Fixed: Ctrl+A, C, X and V in text boxes on AZERTY and Dvorak
- Fixed: the first paste of a session did nothing on Wayland
- Old APK copies are now cleaned up, which can free gigabytes
- Roblox's sandbox is stricter, and logs no longer carry join tickets or your account name
- Dozens of safety and stability fixes

* Thu Nov 05 2026 CatPieLeaf <catpieleaf@proton.me> - 1.2.10-1
- New: logging in and creating accounts now happen on Roblox's own website, inside a Stud window
- Fixed: the login security check that never finished
- New: Stud checks a Roblox APK before importing it, and says what's missing if it can't run it
- Fixed: a crafted link could make Stud send your Roblox session to another website
- Fixed: music no longer lags for a moment when you open the Esc menu
- The microphone now only runs while Roblox is actually using it
- X11: text boxes stay inside Stud's window, OpenGL mode shows its window again, and MangoHud no longer breaks it
- Discord: Rich Presence now finds Flatpak, Vesktop/Equibop and Snap Discord
- Multiple monitors: rotated screens and refresh rates are now correct
- Fixed: rare random crashes, and freezes that never ended
- Dozens of safety and stability fixes

* Mon Nov 02 2026 CatPieLeaf <catpieleaf@proton.me> - 1.2.9-1
- Fixed: the Flatpak started, but Roblox never opened
- New defaults: HiDPI off, upscaling on (RAVU on Vulkan, SGSR on OpenGL)

* Mon Nov 02 2026 CatPieLeaf <catpieleaf@proton.me> - 1.2.8-1
- New setting: HQ Textures (Unstable), in Settings > Graphics
- Textures and game cursors (like Regretevator's) are sharp instead of blurry and blocky
- Keyboard layouts: AZERTY walks on ZQSD, and the number row is the hotbar on every layout

* Mon Nov 02 2026 CatPieLeaf <catpieleaf@proton.me> - 1.2.7-1
- OpenGL mode rebuilt on gfxstream: MSAA, UI gradients and correct highlight outlines on OpenGL
- Windows Graphical Parity (Beta) now works in OpenGL mode as well as Vulkan
- A lot of performance work on the Vulkan path: textures, pipelines, the connection to the engine, and the GPU's own work per frame
- A loading screen while Stud starts, so there's something to look at before the game window appears
- Building from source now needs meson

* Sat Oct 24 2026 CatPieLeaf <catpieleaf@proton.me> - 1.2.6-1
- New setting, on by default: Windows Graphical Parity (Beta), in Settings > Graphics
- Parts get the Windows client's materials: reflections, the shine of sunlight on them, and their normal maps
- Highlight outlines are drawn with High quality MSAA, as they are on Windows

* Sat Oct 24 2026 CatPieLeaf <catpieleaf@proton.me> - 1.2.5-1
- New setting, on by default: Windows Graphical Parity (Beta), in Settings > Graphics
- Parts get the Windows client's materials: reflections, the shine of sunlight on them, and their normal maps
- Highlight outlines are drawn with High quality MSAA, as they are on Windows

* Fri Oct 23 2026 CatPieLeaf <catpieleaf@proton.me> - 1.2.4-1
- Roblox 2.744.1081 opens and plays again
- A Roblox update that needs an Android function Stud doesn't have yet no longer stops the game from opening

* Fri Oct 23 2026 CatPieLeaf <catpieleaf@proton.me> - 1.2.3-1
- Roblox 2.744.1081 opens and plays again
- A Roblox update that needs an Android function Stud doesn't have yet no longer stops the game from opening

* Thu Oct 22 2026 CatPieLeaf <catpieleaf@proton.me> - 1.2.2-1
- Leaving a game, from the menu or by closing the window, no longer freezes Stud
- The camera and cursor no longer stop for a moment every second
- Audio no longer waits for the renderer, so a busy frame is no longer a gap in the sound
- Pasting a script keeps every line, and a very long line no longer crashes Stud
- F11 toggles fullscreen
- The AppImage's login page no longer crashes
- Stud is now a Nix flake

* Tue Oct 06 2026 CatPieLeaf <catpieleaf@proton.me> - 1.2.1-1
- Big performance improvements: the game waits on Stud's renderer far less every frame
- GameMode switch in Settings
- Leaving first person while holding a mouse button no longer teleports the cursor
- An unfocused Stud window no longer grabs or moves your mouse
- X11 mouse look is no longer twice as sensitive as on Wayland
- Stud warns you when the imported Roblox build is out of date

* Sun Oct 04 2026 CatPieLeaf <catpieleaf@proton.me> - 1.2.0-1
- NVIDIA Freezes are GONE!
- Stud presents the game's frames itself, on Wayland and on X11
- No more lag on launching stud
- No black flashes on X11 when a game opens
- Mouse lock and the captured pointer behave the way the game expects
- ANGLE is gone

* Fri Oct 02 2026 CatPieLeaf <catpieleaf@proton.me> - 1.1.11-1
- Resizing, maximizing and restoring the window is smooth on Wayland and X11
- Fixed a leak that made Stud slower the longer it ran
- The AppImage now carries everything it needs, glibc and graphics drivers included, and runs on FUSE-less systems
- The AppImage can update itself in place with AppImageUpdate and other updaters

* Wed Sep 30 2026 CatPieLeaf <catpieleaf@proton.me> - 1.1.10-1
- Initial package
