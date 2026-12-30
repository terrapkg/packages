%bcond check 1

%global __brp_mangle_shebangs_exclude_from ^/usr/src/.*$
%global crate television

Name:           television
Version:        0.15.9
Release:        2%{?dist}
Summary:        Very fast, portable and hackable fuzzy finder for the terminal
SourceLicense:  MIT
License:        (0BSD OR MIT OR Apache-2.0) AND Apache-2.0 AND (Apache-2.0 AND ISC) AND (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR ISC OR MIT) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND BSD-3-Clause AND CDLA-Permissive-2.0 AND ISC AND MIT AND (MIT OR Apache-2.0) AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (MIT OR Zlib OR Apache-2.0) AND MPL-2.0 AND (Unlicense OR MIT) AND Zlib AND (Zlib OR Apache-2.0 OR MIT)
URL:            https://crates.io/crates/television
Source:         %{terra_crates_source}
BuildSystem:    terra_cargo
BuildRequires:  cargo-rpm-macros
BuildRequires:  zig >= 0.17.1
Obsoletes:      rust-television-devel < %{evr}
Obsoletes:      rust-television+default-devel < %{evr}

Packager:       Owen Zimmerman <owen@fyralabs.com>

%description
A very fast, portable and hackable fuzzy finder for the terminal.

%files
%license LICENSE LICENSE.dependencies
%doc CHANGELOG.md CODE_OF_CONDUCT.md CONTRIBUTING.md README.md
%{_bindir}/tv

%changelog
* Wed Dec 30 2026 Owen Zimmerman <owen@fyralabs.com> - 0.15.9-2
- Switch to terra_cargo BuildSystem
