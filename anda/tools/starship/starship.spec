%global crate starship

Name:           starship
Version:        1.28.1
Release:        2%{?dist}
Summary:        Minimal, blazing-fast, and infinitely customizable prompt for any shell! ☄🌌️
SourceLicense:  ISC
License:        ((Apache-2.0 OR MIT) AND BSD-3-Clause) AND (0BSD OR MIT OR Apache-2.0) AND Apache-2.0 AND (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR BSL-1.0 OR MIT) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND (BSD-2-Clause OR MIT OR Apache-2.0) AND BSD-3-Clause AND (CC0-1.0 OR MIT-0 OR Apache-2.0) AND ISC AND MIT AND (MIT AND Apache-2.0) AND (MIT OR Apache-2.0) AND (MIT OR Apache-2.0 OR Zlib) AND (MIT OR Zlib OR Apache-2.0) AND MPL-2.0 AND Unicode-3.0 AND Unlicense AND (Unlicense OR MIT) AND Zlib AND (Zlib OR Apache-2.0 OR MIT)
URL:            https://crates.io/crates/starship
Source:         %{terra_crates_source}
BuildSystem:    terra_cargo
BuildRequires:  cargo-rpm-macros >= 24
BuildRequires:  anda-srpm-macros
BuildRequires:  cmake
BuildRequires:  git-core

Obsoletes:      rust-starship+gix-faster-devel < 1.23.0
Obsoletes:      rust-starship+gix-features-devel < 1.23.0
Obsoletes:      rust-starship+gix-max-perf-devel < 1.23.0
Obsoletes:      rust-starship+libz-ng-sys-devel < 1.23.0
Obsoletes:      rust-starship-devel < %{evr}
Obsoletes:      rust-starship+default-devel < %{evr}
Obsoletes:      rust-starship+battery-devel < %{evr}
Obsoletes:      rust-starship+config-schema-devel < %{evr}
Obsoletes:      rust-starship+notify-devel < %{evr}
Obsoletes:      rust-starship+notify-rust-devel < %{evr}
Obsoletes:      rust-starship+schemars-devel < %{evr}
Obsoletes:      rust-starship+starship-battery-devel < %{evr}

%description
The minimal, blazing-fast, and infinitely customizable prompt for any
shell!

%files
%license LICENSE LICENSE.dependencies
%doc README.md
%{_bindir}/starship

%changelog
* Wed Dec 30 2026 Owen Zimmerman <owen@fyralabs.com> - 1.28.1-2
- Switch to terra_cargo BuildSystem
