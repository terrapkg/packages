%bcond check 1

%global __brp_mangle_shebangs %{nil}
%global crate ouch

Name:           ouch
Version:        0.8.3
Release:        2%{?dist}
Summary:        Command-line utility for easily compressing and decompressing files and directories
SourceLicense:  MIT
License:        (0BSD OR MIT OR Apache-2.0) AND Apache-2.0 AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND BSD-3-Clause AND (BSD-3-Clause AND MIT) AND (BSD-3-Clause OR MIT) AND CC0-1.0 AND LGPL-3.0-only AND MIT AND (MIT OR Apache-2.0) AND (MIT OR Zlib OR Apache-2.0) AND (Unlicense OR MIT) AND Zlib

URL:            https://crates.io/crates/ouch
Source:         %{terra_crates_source}
BuildSystem:    terra_cargo
BuildRequires:  terra-cargo-rpm-macros
BuildRequires:  gcc-c++
BuildRequires:  clang-devel

Packager:       Owen Zimmerman <owen@fyralabs.com>

%description
%{summary}.

%files
%license LICENSE LICENSE.dependencies
%doc CHANGELOG.md CONTRIBUTING.md README.md
%{_bindir}/ouch

%changelog
* Wed Dec 30 2026 Owen Zimmerman <owen@fyralabs.com> - 0.8.3-2
- Switch to terra_cargo BuildSystem
