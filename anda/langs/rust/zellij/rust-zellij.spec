%bcond_without check

%global crate zellij

Name:           rust-zellij
Version:        0.46.1
Release:        1%{?dist}
Summary:        Terminal workspace with batteries included

License:        MIT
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
%doc README.md
%{_bindir}/zellij

%changelog
* Sat Dec 5 2026 Gilver E. <roachy@fyralabs.com> 0.46.1-1
- Updated build
