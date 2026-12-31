%global crate felix
%global __brp_mangle_shebangs_exclude_from ^/usr/src/.*$

Name:           felix
Version:        2.16.1
Release:        2%?dist
Summary:        TUI file manager with vim-like key mapping

SourceLicense:  MIT
License:        (0BSD OR MIT OR Apache-2.0) AND (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND (CC0-1.0 OR MIT-0 OR Apache-2.0) AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (MIT OR Apache-2.0) AND (MIT OR Zlib OR Apache-2.0) AND (Unlicense OR MIT) AND Apache-2.0 AND BSD-3-Clause AND BSL-1.0 AND MIT AND MPL-2.0 AND Unicode-3.0
URL:            https://crates.io/crates/felix
Source:         %{terra_crates_source}
BuildSystem:    terra_cargo
BuildRequires:  terra-cargo-rpm-macros
BuildRequires:  pkgconfig(libgit2)
BuildRequires:  pkgconfig(libzstd)

Packager:       Owen Zimmerman <owen@fyralabs.com>

%description
TUI file manager with vim-like key mapping.

%files
%license LICENSE
%doc CHANGELOG.md
%doc README.md
%{_bindir}/fx

%changelog
* Mon Dec 28 2026 Owen Zimmerman <owen@fyralabs.com> - 2.16.1-2
- Switch to terra_cargo BuildSystem
