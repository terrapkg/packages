%bcond_without check

%global crate zellij

Name:           zellij
Version:        0.46.1
Release:        1%{?dist}
Summary:        Terminal workspace with batteries included
SourceLicense:  MIT
License:        ((Apache-2.0 OR MIT) AND BSD-3-Clause) AND 0BSD AND (0BSD OR MIT OR Apache-2.0) AND Apache-2.0 AND (Apache-2.0 AND MIT) AND (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR ISC OR MIT) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND BSD-2-Clause AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND BSD-3-Clause AND (BSD-3-Clause OR MIT OR Apache-2.0) AND BSL-1.0 AND CC0-1.0 AND (CC0-1.0 OR MIT-0 OR Apache-2.0) AND ISC AND (ISC AND (Apache-2.0 OR ISC)) AND (ISC AND (Apache-2.0 OR ISC) AND Apache-2.0 AND MIT AND BSD-3-Clause AND (Apache-2.0 OR ISC OR MIT) AND (Apache-2.0 OR ISC OR MIT-0)) AND MIT AND (MIT AND BSD-3-Clause) AND (MIT OR Apache-2.0) AND (MIT OR Apache-2.0 OR BSD-2-Clause) AND (MIT OR Apache-2.0 OR Zlib) AND (MIT OR Zlib OR Apache-2.0) AND MPL-2.0 AND Unicode-3.0 AND (Unlicense OR MIT) AND Zlib AND (Zlib OR Apache-2.0 OR MIT)
URL:            https://crates.io/crates/zellij
Source:         %{terra_crates_source}
BuildRequires:  anda-srpm-macros
BuildRequires:  cargo-rpm-macros
BuildRequires:  openssl-devel
BuildRequires:  gcc
BuildRequires:  perl

#BuildRequires:  external:crate:sccache

%description
Terminal workspace with batteries included.

%prep
%autosetup -n %{crate}-%{version_no_tilde}
%cargo_prep_online

%build
%cargo_build

%install
%terra_cargo_install
%cargo_license_summary_online
%{cargo_license_online} > LICENSE.dependencies

%files
%license LICENSE.md
%license LICENSE.dependencies
%doc README.md
%{_bindir}/%{name}
%{_bindir}/%{name}-terminal

%changelog
* Sat Dec 5 2026 Gilver E. <roachy@fyralabs.com> 0.46.1-1
- Updated build
