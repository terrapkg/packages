%global features "sound,clipboard"
%global crate bacon

Name:           bacon
Version:        3.27.0
Release:        2%{?dist}
Summary:        Background rust compiler
Packager:       Olivia <git@olivia.sh>, Owen Zimmerman <owen@fyralabs.com>

SourceLicense:  AGPL-3.0-or-later
License:        %{sourcelicense} AND ((MIT OR Apache-2.0) AND Unicode-3.0) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND (CC0-1.0 OR MIT-0 OR Apache-2.0) AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (MIT OR Apache-2.0 OR Zlib) AND (MIT OR Apache-2.0) AND (Unlicense OR MIT) AND (Zlib OR Apache-2.0 OR MIT) AND AGPL-3.0 AND Apache-2.0 AND CC0-1.0 AND ISC AND MIT AND Zlib
URL:            https://crates.io/crates/bacon
Source:         %{terra_crates_source}
BuildSystem:    terra_cargo
BuildRequires:  cargo-rpm-macros
BuildRequires:  alsa-lib-devel
Obsoletes:      rust-bacon < %{evr}
Obsoletes:      rust-bacon-devel < %{evr}
Obsoletes:      rust-bacon+default-devel < %{evr}
Obsoletes:      rust-bacon+arboard-devel < %{evr}
Obsoletes:      rust-bacon+clipboard-devel < %{evr}
Obsoletes:      rust-bacon+rodio-devel < %{evr}
Obsoletes:      rust-bacon+sound-devel < %{evr}

%description
%{summary}.

%build
%{cargo_build -f %{features}}
%{cargo_license_summary_online -f %{features}}
%{cargo_license_online -f %{features}} > LICENSE.dependencies

%license LICENSE LICENSE.dependencies
%doc CHANGELOG.md CONTRIBUTING.md README.md
%{_bindir}/bacon

%changelog
* Mon Dec 28 2026 Owen Zimmerman <owen@fyralabs.com> - 3.27.0-2
- Switch to terra_cargo BuildSystem

* Sun Jul 19 2026 Olivia <git@olivia.sh> - 3.24.0-2
- Update packager
