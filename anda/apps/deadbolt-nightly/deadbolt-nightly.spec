%global commit 86f1e5b6dd9be643c8ceb1c6d41709382287ba5c
%global shortcommit %{sub %{commit} 1 7}
%global commit_date 20261205
%global appid anomaly.deadbolt
%global name_pretty Deadbolt
%global appstream_component desktop-application
%global developer Anomaly Innovations
%global org ly.anoma
%global appstream_description Deadbolt is a local-first password manager. Devices sync directly with each other over iroh and join only by pairing from a device that already has the vault.

%global ver 0

Name:          deadbolt-nightly
Version:       %{ver}^%{commit_date}git.%{shortcommit}
Release:       1%{?dist}
Summary:       Decentralized, peer-to-peer password manager
SourceLicense: MIT
License:       %{sourcelicense} AND ((Apache-2.0 OR MIT) AND BSD-3-Clause) AND ((MIT OR Apache-2.0) AND Unicode-3.0) AND (0BSD OR MIT OR Apache-2.0) AND (Apache-2.0 AND ISC) AND (Apache-2.0 AND MIT) AND (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR ISC OR MIT) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND (BSD-3-Clause OR Apache-2.0) AND (BSD-3-Clause OR MIT OR Apache-2.0) AND (CC0-1.0 OR Apache-2.0 OR Apache-2.0 WITH LLVM-exception) AND (CC0-1.0 OR MIT-0 OR Apache-2.0) AND (MIT AND Apache-2.0) AND (MIT OR Apache-2.0 OR BSD-1-Clause) AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (MIT OR Apache-2.0 OR Zlib) AND (MIT OR Apache-2.0) AND (MIT OR Zlib OR Apache-2.0) AND (Unlicense OR MIT) AND (Zlib OR Apache-2.0 OR MIT) AND Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND BSL-1.0 AND CDLA-Permissive-2.0 AND ISC AND MIT AND MPL-2.0 AND UNLICENSED AND Unicode-3.0 AND Unlicense AND Zlib
URL:           https://deadbolt.pw
Source0:       https://github.com/anomalyco/deadbolt/archive/%{commit}/deadbolt-%{commit}.tar.gz
Source1:       %{appid}.desktop
Source2:       %{appid}.metainfo.xml
BuildSystem:   terra_cargo
BuildRequires: cargo4rpm
BuildRequires: anda-srpm-macros
BuildRequires: cargo-rpm-macros
BuildRequires: desktop-file-utils
BuildRequires: gcc
BuildRequires: pkgconfig(xkbcommon)
BuildRequires: pkgconfig(wayland-client)
BuildRequires: terra-appstream-helper
Requires:      hicolor-icon-theme
Provides:      deadbolt = %{evr}
Conflicts:     deadbolt
Packager:      Cypress Reed <cypress@fyralabs.com>

%description
Deadbolt is a local-first password manager. Devices sync directly with each
other over iroh and join only by pairing from a device that already has the
vault. Includes the headless deadbolt CLI/daemon and the deadbolt-ui app.

%prep -a
sed -i '/^\[workspace\]$/a default-members = ["crates/cli", "crates/app"]' Cargo.toml

%generate_buildrequires
%{nil}

%build -p
export DEADBOLT_BUILD_CHANNEL=dev

%install -a
install -Dm644 crates/cli/assets/deadbolt.svg %{buildroot}%{_scalableiconsdir}/%{appid}.svg
%desktop_file_install %{SOURCE1}
%terra_appstream -o %{SOURCE2}

%check -a
%desktop_file_validate %{buildroot}%{_appsdir}/%{appid}.desktop

%files
%doc README.md docs/
%license LICENSE LICENSE.dependencies
%{_bindir}/deadbolt
%{_bindir}/deadbolt-ui
%{_appsdir}/%{appid}.desktop
%{_metainfodir}/%{appid}.metainfo.xml
%{_scalableiconsdir}/%{appid}.svg

%changelog
* Sat Dec 05 2026 Cypress <cypress@fyralabs.com>
- Initial package
