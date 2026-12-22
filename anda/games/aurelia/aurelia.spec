Name:                   aurelia
Version:                0.7.1
Release:                1%{?dist}
Summary:                Headless command-line Steam client
SourceLicense:          GPL-3.0-or-later AND MIT
License:                (%{sourcelicense}) AND (ISC AND (Apache-2.0 OR ISC)) AND (BSD-3-Clause OR MIT OR Apache-2.0) AND (Apache-2.0 OR ISC OR MIT) AND (Apache-2.0 OR MIT) AND (Apache-2.0 OR BSL-1.0) AND (MIT OR Zlib OR Apache-2.0) AND (0BSD OR MIT OR Apache-2.0) AND CDLA-Permissive-2.0 AND Zlib AND (ISC AND (Apache-2.0 OR ISC) AND Apache-2.0 AND MIT AND BSD-3-Clause AND (Apache-2.0 OR ISC OR MIT) AND (Apache-2.0 OR ISC OR MIT-0)) AND MIT AND ((MIT OR Apache-2.0) AND Unicode-3.0) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND GPL-3.0-or-later AND Apache-2.0 AND MPL-2.0 AND Unicode-3.0 AND (CC0-1.0 OR MIT-0 OR Apache-2.0) AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND ISC AND ((Apache-2.0 OR MIT) AND BSD-3-Clause) AND BSD-3-Clause AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (Unlicense OR MIT)
URL:                    https://github.com/Drackrath/Aurelia
Source0:                %{url}/archive/refs/tags/v%{version}.tar.gz
BuildSystem:            terra_cargo
BuildRequires:          cargo-rpm-macros
BuildRequires:          cmake
BuildRequires:          pkgconfig(openssl)
BuildRequires:          pkgconfig(dbus-1)
BuildRequires:          pkgconfig(libzstd)
BuildRequires:          cargo4rpm
Packager:               Owen Zimmerman <owen@fyralabs.com>

%description
Headless command-line Steam client for Linux, macOS and Windows.
Written in Rust. Install, update and launch Steam games (native,
Proton/Wine on Linux, in-Wine Steam on macOS) from the terminal,
plus Steam Cloud saves, Workshop, DLC, collections and friends &
chat. An open-source SteamCMD and OpenSteamClient
alternative, scriptable with --json.

%files
%doc README.md
%license LICENSE LICENSE.dependencies
%{_bindir}/aurelia

%changelog
* Tue Dec 15 2026 Owen Zimmerman <owen@fyralabs.com> - 0.6.0-1
- Initial commit
