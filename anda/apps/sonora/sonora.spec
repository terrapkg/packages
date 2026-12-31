%undefine __brp_mangle_shebangs

%global appid           io.github.nolight132.sonora

# Causes sig9 if default level is kept
%global rustflags_debuginfo 1

Name:                   sonora
Version:                0.55.2
Release:                1%{?dist}
Summary:                A native, familiar music streaming client
SourceLicense:          GPL-3.0-or-later
License:                %{sourcelicense} AND ((Apache-2.0 OR MIT) AND BSD-3-Clause) AND ((MIT OR Apache-2.0) AND Apache-2.0) AND ((MIT OR Apache-2.0) AND Unicode-3.0) AND (0BSD OR Apache-2.0) AND (0BSD OR MIT OR Apache-2.0) AND (Apache-2.0 AND ISC) AND (Apache-2.0 AND MIT) AND (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR GPL-2.0-only) AND (Apache-2.0 OR ISC OR MIT) AND (Apache-2.0 OR MIT OR Unlicense) AND (Apache-2.0 OR MIT OR Zlib) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND (BSD-2-Clause OR MIT OR Apache-2.0) AND (BSD-3-Clause AND MIT) AND (BSD-3-Clause OR Apache-2.0) AND (BSD-3-Clause OR MIT OR Apache-2.0) AND (BSD-3-Clause OR MIT) AND (CC0-1.0 OR MIT-0 OR Apache-2.0) AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (MIT OR Apache-2.0 OR Zlib) AND (MIT OR Apache-2.0) AND (MIT OR BSD-3-Clause) AND (MIT OR Zlib OR Apache-2.0) AND (Unlicense OR MIT) AND (Zlib OR Apache-2.0 OR MIT) AND 0BSD AND Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND BSL-1.0 AND CC0-1.0 AND CDLA-Permissive-2.0 AND GPL-3.0 AND GPL-3.0-or-later AND ISC AND MIT AND MPL-2.0 AND Unicode-3.0 AND Unlicense AND Zlib
URL:                    https://sonorahq.org/
Source0:                https://github.com/sonorahq/sonora/archive/refs/tags/v%{version}.tar.gz
BuildSystem:            terra_cargo
BuildRequires:          cargo-rpm-macros
BuildRequires:          cmake
BuildRequires:          pkgconfig(alsa)
BuildRequires:          pkgconfig(dbus-1)
BuildRequires:          pkgconfig(sqlcipher)
BuildRequires:          pkgconfig(sqlite3)
BuildRequires:          pkgconfig(wayland-client)
BuildRequires:          pkgconfig(openssl)
BuildRequires:          pkgconfig(fontconfig)
BuildRequires:          pkgconfig(xkbcommon)
BuildRequires:          pkgconfig(xkbcommon-x11)
BuildRequires:          cargo4rpm
BuildRequires:          gcc-c++
BuildRequires:          desktop-file-utils
BuildRequires:          terra-appstream-rpm-macros
Packager:               Owen Zimmerman <owen@fyralabs.com>

%description
%{summary}.

%install -a
install -Dm644 packaging/flatpak/%{appid}.metainfo.xml  %{buildroot}%{_metainfodir}/%{appid}.metainfo.xml
install -Dm644 assets/linux/sonora.svg                  %{buildroot}%{_scalableiconsdir}/sonora.svg
install -Dm644 assets/linux/sonora.desktop              %{buildroot}%{_appsdir}/%{appid}.desktop
%terra_appstream

%files
%doc README.md docs/*.md
%license COPYING LICENSE.dependencies
%{_bindir}/sonora
%{_metainfodir}/%{appid}.metainfo.xml
%{_scalableiconsdir}/sonora.svg
%{_appsdir}/%{appid}.desktop

%changelog
* Thu Dec 17 2026 Owen Zimmerman <owen@fyralabs.com> - 0.54.0-1
- Initial commit
