%global crate joshuto
%global __brp_mangle_shebangs %{nil}

Name:           joshuto
Version:        0.9.9
Release:        2%?dist
Summary:        Terminal file manager inspired by ranger

SourceLicense:  LGPL-3.0-or-later
License:        ((MIT OR Apache-2.0) AND NCSA) AND (0BSD OR MIT OR Apache-2.0) AND (Apache-2.0 OR BSL-1.0 OR MIT) AND (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception) AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND (CC0-1.0 OR Apache-2.0) AND (MIT AND Apache-2.0) AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (MIT OR Apache-2.0 OR Zlib) AND (MIT OR Apache-2.0) AND (MIT OR Zlib OR Apache-2.0) AND (MIT-0 OR MIT OR Apache-2.0) AND (Unlicense OR MIT) AND (Zlib OR Apache-2.0 OR MIT) AND Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND BSL-1.0 AND CC0-1.0 AND GPL-3.0-or-later AND ISC AND LGPL-3.0-or-later AND MIT AND MPL-2.0 AND Unicode-3.0 AND Zlib
URL:            https://crates.io/crates/joshuto
Source:         %{terra_crates_source}
BuildSystem:    terra_cargo
BuildRequires:  terra-cargo-rpm-macros
BuildRequires:  pkgconfig(libgit2)

%description
Terminal file manager inspired by ranger.

%files
%license LICENSE
%doc README.md
%{_bindir}/joshuto

%changelog
* Tue Dec 29 2026 Owen Zimmerman <owen@fyralabs.com> - 0.9.9-2
- Switch to terra_cargo BuildSystem
