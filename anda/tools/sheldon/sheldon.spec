%global crate sheldon

Name:           sheldon
Version:        0.8.6
Release:        2%{?dist}
Summary:        Fast, configurable, shell plugin manager
SourceLicense:  MIT OR Apache-2.0
License:        (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND MIT AND (MIT OR Apache-2.0) AND (MIT OR Apache-2.0 OR Zlib) AND (Unlicense OR MIT) AND (Zlib OR Apache-2.0 OR MIT)
URL:            https://sheldon.cli.rs
Source:         %{terra_crates_source}
BuildSystem:    terra_cargo
BuildRequires:  terra-cargo-rpm-macros
BuildRequires:  pkgconfig(openssl)
BuildRequires:  zlib-ng-compat-devel

Packager:       Owen Zimmerman <owen@fyralabs.com>

%description
%{summary}.

%files
%license LICENSE-APACHE LICENSE-MIT LICENSE.dependencies
%doc README.md
%{_bindir}/sheldon

%changelog
* Mon Dec 28 2026 Owen Zimmerman <owen@fyralabs.com> - 0.8.6-2
- Switch to terra_cargo BuildSystem
