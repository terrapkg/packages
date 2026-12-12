%global submodule_vendor_SDL       f00dc919ca35b9756316e86c4777392de442f9b2
%global submodule_vendor_SDL_mixer 72a81869b45e249e8e67102db4e98dd2441f05a1
%global submodule_vendor_SDL_ttf   a1ce3670aec736ecbf0936c43f2f0cc53aa61e5b
%global submodule_vendor_jsoncpp   8519b8381f3c741ad1421f88237b1deda0b11412

Name:           freegemas
Version:        26.11
Release:        1%{?dist}
Summary:        Freegemas is an open source version of the well known Bejeweled, built in C++ using SDL2

License:        GPL-2.0-or-later AND MIT AND Zlib
URL:            https://github.com/josetomastocino/freegemas
Source0:        %{url}/archive/refs/tags/%{version}.tar.gz
Source1:        https://github.com/libsdl-org/SDL/archive/%{submodule_vendor_SDL}.tar.gz
Source2:        https://github.com/libsdl-org/SDL_mixer/archive/%{submodule_vendor_SDL_mixer}.tar.gz
Source3:        https://github.com/libsdl-org/SDL_ttf/archive/%{submodule_vendor_SDL_ttf}.tar.gz
Source4:        https://github.com/open-source-parsers/jsoncpp/archive/%{submodule_vendor_jsoncpp}.tar.gz

BuildSystem:    cmake
BuildOption:    -DCMAKE_POLICY_VERSION_MINIMUM='3.5'
BuildOption:    -Wno-dev
BuildOption:    -DSDL_X11_XCURSOR=OFF
BuildOption:    -DSDL_X11_XINPUT=OFF
BuildOption:    -DSDL_X11_XFIXES=OFF
BuildOption:    -DSDL_X11_XRANDR=OFF
BuildOption:    -DSDL_X11_XSCRNSAVER=OFF
BuildOption:    -DSDL_X11_XTEST=OFF
BuildOption:    -DJSONCPP_WITH_INSTALL=OFF
BuildRequires:  cmake
BuildRequires:  cmake-rpm-macros
BuildRequires:  gcc-c++
BuildRequires:  freetype-devel
BuildRequires:  pkgconfig(libpipewire-0.3)
BuildRequires:  pkgconfig(libpulse)
BuildRequires:  pkgconfig(alsa)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-protocols)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(libdecor-0)

Provides:       bundled(sdl)
Provides:       bundled(sdl_mixer)
Provides:       bundled(sdl_ttf)
Provides:       bundled(jsoncpp)

Packager:       Owen Zimmerman <owen@fyralabs.com>

%description
%{summary}.

%prep -a
%submodule_setup vendor/SDL
%submodule_setup vendor/SDL_mixer
%submodule_setup vendor/SDL_ttf
%submodule_setup vendor/jsoncpp
sed -i 's/set(SDLTTF_VENDORED ON /set(SDLTTF_VENDORED OFF /' vendor/include_dependencies.cmake

%files
%doc README.md
%license LICENSE
%{_bindir}/freegemas
%{_appsdir}/freegemas.desktop
%{_datadir}/freegemas/
%{_hicolordir}/64x64/apps/freegemas.png

%changelog
* Sat Dec 12 2026 Owen Zimmerman <owen@fyralabs.com> - 26.11-1
- Initial commit
