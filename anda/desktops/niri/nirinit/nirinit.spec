%global crate   nirinit

Name:           nirinit
Version:        0.3.1
Release:        2%{?dist}
Summary:        A session manager for Niri that automatically saves and restores your window layout
URL:            https://crates.io/crates/nirinit
Source0:        %{terra_crates_source}
Source1:        nirinit.service
SourceLicense:  MPL-2.0
License:        %{sourcelicense} AND (MIT OR Apache-2.0) AND MIT AND GPL-3.0-or-later AND EUPL-1.2 AND (Unlicense OR MIT)
BuildSystem:    terra_cargo
BuildRequires:  cargo-rpm-macros
BuildRequires:  systemd-rpm-macros
BuildRequires:  cargo4rpm
Packager:       Its-J <jonah@fyralabs.com>

%description
%{summary}.

%install -a
cp %{S:1} .
mkdir -p %{buildroot}%{_userunitdir}/
install nirinit.service %{buildroot}%{_userunitdir}/nirinit.service

%post
%systemd_user_post nirinit.service

%preun
%systemd_user_preun nirinit.service

%postun
%systemd_user_postun_with_restart nirinit.service

%files
%{_bindir}/%{name}
%{_userunitdir}/nirinit.service
%license LICENSE.md LICENSE.dependencies
%doc README.md

%changelog
* Thu Dec 03 2026 Owen Zimmerman <owen@fyralabs.com> - 0.3.1-2
- Vendor systemd service

* Fri Nov 06 2026 Its-J <jonah@fyralabs.com> - 0.3.1-1
- Initial package
