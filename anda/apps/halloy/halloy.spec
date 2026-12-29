%bcond check 1
%global appid org.squidowl.halloy

Name:           halloy
Version:        2026.10.1
Release:        2%{?dist}
Summary:        An open-source IRC client written in Rust, with the Iced GUI library
Packager:       Yoong jin <solomoncyj@gmail.com>
SourceLicense:  GPL-3.0-or-later
License:        (0BSD OR MIT OR Apache-2.0) AND Apache-2.0 AND (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR ISC OR MIT) AND (Apache-2.0 OR MIT) AND ((Apache-2.0 OR MIT) AND BSD-3-Clause) AND (Apache-2.0 WITH LLVM-exception) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND BSD-2-Clause AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND (BSD-2-Clause OR MIT OR Apache-2.0) AND BSD-3-Clause AND (BSD-3-Clause OR MIT OR Apache-2.0) AND BSL-1.0 AND CC0-1.0 AND (CC0-1.0 OR Apache-2.0) AND (GPL-3.0+ OR BSD-3-Clause) AND (GPL-3.0-or-later) AND ISC AND (LGPL-3.0-or-later OR MPL-2.0) AND MIT AND (MIT AND (MIT OR Apache-2.0)) AND (MIT OR Apache-2.0) AND ((MIT OR Apache-2.0) AND NCSA) AND ((MIT OR Apache-2.0) AND Unicode-3.0) AND (MIT OR Apache-2.0 OR BSD-1-Clause) AND (MIT OR Apache-2.0 OR CC0-1.0) AND (MIT OR Apache-2.0 OR Zlib) AND (MIT OR Zlib OR Apache-2.0) AND MPL-2.0 AND Unicode-3.0 AND Unlicense AND (Unlicense OR MIT) AND Zlib AND (Zlib OR Apache-2.0 OR MIT)

URL:            https://github.com/squidowl/halloy
Source:         %{url}/archive/refs/tags/%{version}.tar.gz

BuildSystem:    terra_cargo
BuildRequires:  cmake
BuildRequires:  alsa-lib-devel
BuildRequires:  cargo-rpm-macros
BuildRequires:  desktop-file-utils
BuildRequires:  openssl-devel
BuildRequires:  terra-desktop-files-rpm-macros
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(sqlcipher)
BuildRequires:  pkgconfig(sqlite3)
BuildRequires:  pkgconfig(wayland-client)

%description
%{summary}.

%install -a
%desktop_file_install assets/linux/%{appid}.desktop
install -Dpm644 assets/linux/%{appid}.appdata.xml -t %{buildroot}%{_datadir}/metainfo

mkdir -p %{buildroot}%{_datadir}
cp -r assets/linux/icons -t %{buildroot}%{_datadir}

%files
%license LICENSE inno/license.rtf LICENSE.dependencies
%doc CHANGELOG.md README.md
%{_bindir}/halloy
%{_appsdir}/%{appid}.desktop
%{_metainfodir}/%{appid}.appdata.xml
%{_hicolordir}/16x16/apps/%{appid}.png
%{_hicolordir}/24x24/apps/%{appid}.png
%{_hicolordir}/32x32/apps/%{appid}.png
%{_hicolordir}/48x48/apps/%{appid}.png
%{_hicolordir}/64x64/apps/%{appid}.png
%{_hicolordir}/96x96/apps/%{appid}.png
%{_hicolordir}/128x128/apps/%{appid}.png
%{_hicolordir}/256x256/apps/%{appid}.png
%{_hicolordir}/512x512/apps/%{appid}.png

%changelog
* Mon Dec 28 2026 Owen Zimmerman <owen@fyralabs.com> - 2026.10.1-2
- Switch to terra_cargo BuildSystem
