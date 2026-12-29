%global crate create-tauri-app

Name:           create-tauri-app
Version:        4.8.1
Release:        2%{?dist}
Summary:        Rapidly scaffold out a new Tauri app project
SourceLicense:  Apache-2.0 OR MIT
License:        Apache-2.0 AND (Apache-2.0 OR BSL-1.0 OR MIT) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND MIT AND (MIT OR Apache-2.0) AND (Unlicense OR MIT) AND Zlib
URL:            https://v2.tauri.app/start/create-project
Source:         %{terra_crates_source}
BuildRequires:  anda-srpm-macros
BuildRequires:  cargo-rpm-macros
Suggests:       tauri
Packager:       Gilver E. <roachy@fyralabs.com>

%description
%{summary}.

%prep
%autosetup -n %{crate}-%{version} -p1
%cargo_prep_online

%build
%cargo_build

%install
%{__install} -Dm755 target/rpm/cargo-create-tauri-app %{buildroot}%{_bindir}/%{name}
%{cargo_license_online} > LICENSE.dependencies

%files
%license LICENSE.spdx LICENSE_APACHE-2.0 LICENSE_MIT LICENSE.dependencies
%doc CHANGELOG.md CONTRIBUTING.md README.md
%{_bindir}/%{name}

%changelog
* Fri Dec 26 2025 Gilver E. <roachy@fyralabs.com> - 4.6.2-1
- Initial package
