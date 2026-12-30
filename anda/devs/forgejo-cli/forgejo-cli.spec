%global crate forgejo-cli

Name:          %{crate}
Version:       0.7.0
Release:       1%{?dist}
Summary:       CLI application for interacting with Forgejo
SourceLicense: Apache-2.0 OR MIT
License:       ((Apache-2.0 OR MIT) AND BSD-3-Clause) AND ((MIT OR Apache-2.0) AND Unicode-3.0) AND ((MIT OR Apache-2.0) AND Unicode-DFS-2016) AND Apache-2.0 AND (Apache-2.0 OR GPL-2.0-only) AND (Apache-2.0 OR ISC OR MIT) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND BSD-2-Clause AND BSD-3-Clause AND CDLA-Permissive-2.0 AND ISC AND (ISC AND (Apache-2.0 OR ISC)) AND (ISC AND (Apache-2.0 OR ISC) AND Apache-2.0 AND MIT AND BSD-3-Clause AND (Apache-2.0 OR ISC OR MIT) AND (Apache-2.0 OR ISC OR MIT-0)) AND MIT AND (MIT OR Apache-2.0) AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND MPL-2.0 AND Unicode-3.0 AND (Unlicense OR MIT) AND (Zlib OR Apache-2.0 OR MIT)
URL:           https://codeberg.org/forgejo-contrib/forgejo-cli
Source0:       %{terra_crates_source}
BuildRequires: cargo-rpm-macros
BuildRequires: terra-cargo-rpm-macros
BuildRequires: pkgconfig(openssl)
Packager:      Gilver E. <roachy@fyralabs.com>

%description
fj, a CLI client for Forgejo akin to gh, glab, or tea!

%prep
%autosetup
%cargo_prep_online

%build
%cargo_build

%install
%terra_cargo_install
%cargo_license_summary_online
%{cargo_license_online} > LICENSE.dependencies

%files
%license LICENSE-APACHE
%license LICENSE-MIT
%license LICENSE.dependencies
%doc README.md
%{_bindir}/fj

%changelog
* Sat Dec 5 2026 Gilver E. <roachy@fyralabs.com> - 0.7.0-1
- Initial package

