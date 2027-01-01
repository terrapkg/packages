%global ver 0.1.0
%global commitdate 20261201
%global commit 5db556403130007a98097ea47d428c91ea093db1
%global shortcommit %{sub %{commit} 0 7}
%global appid dev.edfloreshz.Boards

Name:           boards
Version:        %{ver}^%{commitdate}.git%{shortcommit}
Release:        1%{?dist}
Summary:        Boards is a Trello like application for COSMIC

SourceLicense:  GPL-3.0-only
License:        %{sourcelicense} AND (BSD-3-Clause OR MIT OR Apache-2.0) AND Apache-2.0 AND MIT AND (MIT OR Apache-2.0 OR Zlib) AND (0BSD OR MIT OR Apache-2.0) AND BSD-2-Clause AND Zlib AND MIT AND (Apache-2.0 OR GPL-2.0-only) AND GPL-3.0 AND ((MIT OR Apache-2.0) AND Unicode-3.0) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND Apache-2.0 AND MPL-2.0 AND (MIT OR Apache-2.0 OR CC0-1.0) AND Unicode-3.0 AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND CC0-1.0 AND (BSD-3-Clause OR Apache-2.0) AND BSL-1.0 AND ISC AND (MIT OR LGPL-3.0-or-later) AND BSD-3-Clause AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (Unlicense OR MIT)

URL:            https://github.com/cosmic-utils/boards
Source0:        %{url}/archive/%{commit}.tar.gz

BuildRequires:  terra-cargo-rpm-macros
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  desktop-file-utils

Packager:       Owen Zimmerman <owen@fyralabs.com>

%description
%{summary}.

%prep
%autosetup -C
%cargo_prep_online
%cargo_license_summary_online

%build
%cargo_build
%{cargo_license_online} > LICENSE.dependencies

%install
install -Dm0755 target/rpm/boards                               %{buildroot}%{_bindir}/boards
install -Dm644  resources/app.desktop                           %{buildroot}%{_appsdir}/%{appid}.desktop
install -Dm0644 resources/app.metainfo.xml                      %{buildroot}%{_metainfodir}/%{appid}.metainfo.xml
install -Dm0644 resources/icons/hicolor/scalable/apps/icon.svg  %{buildroot}%{_scalableiconsdir}/%{appid}.svg

%terra_appstream

%files
%license LICENSE LICENSE.dependencies
%doc README.md
%{_bindir}/boards
%{_appsdir}/%{appid}.desktop
%{_metainfodir}/%{appid}.metainfo.xml
%{_scalableiconsdir}/%{appid}.svg

%changelog
* Wed Sep 02 2026 Owen Zimmerman <owen@fyralabs.com>
- Initial commit
