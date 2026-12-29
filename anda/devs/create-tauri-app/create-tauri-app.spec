%global crate create-tauri-app

Name:           create-tauri-app
Version:        4.8.1
Release:        2%{?dist}
Summary:        Rapidly scaffold out a new tauri app project
License:        Apache-2.0 OR MIT
URL:            https://crates.io/crates/create-tauri-app
Source:         %{terra_crates_source}
BuildRequires:  anda-srpm-macros
BuildRequires:  cargo-rpm-macros
Suggests:       tauri
Packager:       Gilver E. <roachy@fyralabs.com>

%prep
%autosetup -n %{crate}-%{version} -p1
%cargo_prep_online

%build
%cargo_build

%install
%terra_cargo_install
%{cargo_license_online} > LICENSE.dependencies

%files
%license LICENSE.spdx LICENSE_APACHE-2.0 LICENSE_MIT LICENSE.dependencies
%doc CHANGELOG.md CONTRIBUTING.md README.md
%{_bindir}/%{name}

%changelog
* Fri Dec 26 2025 Gilver E. <roachy@fyralabs.com> - 4.6.2-1
- Initial package
