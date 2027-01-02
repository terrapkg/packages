%global crate xdvdfs-cli

Name:           xdvdfs-cli
Version:        0.8.3
Release:        2%{?dist}
Summary:        Tool for interacting with XISO/XDVDFS images

SourceLicense:  MIT
License:        ((Apache-2.0 OR MIT) AND BSD-3-Clause) AND (Apache-2.0 OR MIT) AND MIT AND (MIT AND BSD-3-Clause) AND (MIT OR Apache-2.0) AND (Unlicense OR MIT) AND Zlib
URL:            https://crates.io/crates/xdvdfs-cli
Source:         %{terra_crates_source}
Source1:		https://raw.githubusercontent.com/antangelo/xdvdfs/v%version/LICENSE
Packager:		madonuko <mado@fyralabs.com>

BuildSystem:    terra_cargo
BuildRequires:  terra-cargo-rpm-macros
Provides:       xdvdfs = %{evr}
Obsoletes:      xdvdfs < %{evr}

%description
Tool for interacting with XISO/XDVDFS images.

%prep -a
cp %{S:1} LICENSE

%files
%license LICENSE LICENSE.dependencies
%doc README.md
%{_bindir}/xdvdfs

%changelog
* Wed Dec 30 2026 Owen Zimmerman <owen@fyralabs.com> - 0.8.3-2
- Switch to terra_cargo BuildSystem
