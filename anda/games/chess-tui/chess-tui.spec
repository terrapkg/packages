%bcond check 1

%global crate chess-tui

Name:           chess-tui
Version:        2.9.0
Release:        2%{?dist}
Summary:        Rusty chess game in your terminal 🦀

SourceLicense:  MIT
License:        (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND MIT AND (MIT OR Apache-2.0) AND MPL-2.0 AND (Unlicense OR MIT) AND Zlib
URL:            https://crates.io/crates/chess-tui
Source:         %{terra_crates_source}
BuildSystem:    terra_cargo
BuildRequires:  cargo-rpm-macros
BuildRequires:  cmake
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(alsa)
Obsoletes:      rust-chess-tui-devel < %{evr}
Obsoletes:      rust-chess-tui+default-devel < %{evr}
Obsoletes:      rust-chess-tui+chess-tui-devel < %{evr}

%description
%{summary}.

%files
%license LICENSE LICENSE.dependencies
%doc CONTRIBUTING.md README.md
%{_bindir}/chess-tui

%changelog
* Tue Dec 29 2026 Owen Zimmerman <owen@fyralabs.com> - 2.9.0-2
- Switch to terra_cargo BuildSystem
