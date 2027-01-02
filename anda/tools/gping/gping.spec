%global __brp_mangle_shebangs %{nil}

%bcond check 1

%global crate gping

Name:           gping
Version:        1.21.0
Release:        2%{?dist}
Summary:        Ping, but with a graph

SourceLicense:  MIT
License:        (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND MIT AND (MIT AND Apache-2.0) AND (MIT OR Apache-2.0) AND Unicode-3.0 AND (Unlicense OR MIT) AND Zlib
URL:            https://crates.io/crates/gping
Source:         %{terra_crates_source}
Source1:        https://github.com/orf/gping/blob/gping-v%version/LICENSE
BuildSystem:    terra_cargo
BuildRequires:  terra-cargo-rpm-macros

Packager:       Owen Zimmerman <owen@fyralabs.com>

%description
%{summary}.

%install -a
cp %{S:1} .

%files
%license LICENSE LICENSE.dependencies
%doc readme.md
%{_bindir}/gping

%changelog
* Mon Dec 28 2026 Owen Zimmerman <owen@fyralabs.com> - 1.21.0-2
- Switch to terra_cargo BuildSystem
