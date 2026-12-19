%define appid   org.ecwolf.ECWolf

Name:           ecwolf
Version:        1.4.2
Release:        2%{?dist}
Summary:        An opensource implementation of Wolfenstein3D engine
License:        GPL-2.0-only
Url:            https://maniacsvault.net/ecwolf
Source0:        https://github.com/ECWolfEngine/ECWolf/archive/refs/tags/%{version}.tar.gz
Patch1:         ecwolf-no-rpath.patch
Patch2:         ecwolf-fix-path.patch

Packager:       Owen Zimmerman <owen@fyralabs.com>

BuildSystem:    cmake
BuildOption:    -DINTERNAL_ZLIB=OFF
BuildOption:    -DINTERNAL_BZIP2=OFF
BuildOption:    -DINTERNAL_JPEG=OFF
BuildOption:    -DUSE_LIBTEXTSCREEN=OFF
BuildOption:    -DGPL=ON
BuildRequires:  gcc-c++
BuildRequires:  cmake
BuildRequires:  cmake-rpm-macros
BuildRequires:  pkgconfig(bzip2)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(SDL2_mixer)
BuildRequires:  pkgconfig(SDL2_net)
BuildRequires:  cmake(SDL2)

Provides:       bundled(gdtoa)
Provides:       bundled(lzma)

%description
ECWolf is a port of the Wolfenstein 3D engine based of Wolf4SDL.

%prep -a
# remove bundled libs
rm -Rf deps/{bzip2,zlib,jpeg-6b,SDL,SDL_mixer,SDL_net,textscreen}
sed -e 's|/usr/local/share/games/wolf3d|%_datadir/wolf3d|g' -i docs/ecwolf.6

%install -a
%terra_appstream
mkdir -p %{buildroot}%{_bindir}
%{__ln_s} %{buildroot}%{_prefix}/games/ecwolf %{buildroot}%{_bindir}/ecwolf

%files
%doc docs/license-gpl.txt docs/license-id.txt
%doc README.md PHILOSOPHY.md docs/changelog
%{_scalableiconsdir}/%{appid}.svg
%{_pkgdocdir}/copyright
# Fails if %%{_pkgdocdir} is used?
%{_datadir}/doc/ecwolf/changelog.gz
%{_datadir}/ecwolf/
%{_mandir}/man6/*
# Yes this is a real directory
%{_prefix}/games/ecwolf
%{_bindir}/ecwolf
%{_metainfodir}/%{appid}.metainfo.xml
%{_appsdir}/%{appid}.desktop

%changelog
* Thu Dec 17 2026 Owen Zimmerman <owen@fyralabs.com> - 1.4.2-1
- Initial commit
