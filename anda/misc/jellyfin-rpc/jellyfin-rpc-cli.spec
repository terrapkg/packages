%bcond_with check

%global crate jellyfin-rpc-cli

Name:           jellyfin-rpc-cli
Version:        1.3.5
Release:        2%{?dist}
Summary:        Displays the content you're currently watching on Discord!

SourceLicense:  GPL-3.0-or-later
License:        %{sourcelicense}
URL:            https://crates.io/crates/jellyfin-rpc-cli
Source0:        %{terra_crates_source}
Source1:        https://raw.githubusercontent.com/Radiicall/jellyfin-rpc/%version/LICENSE
Packager:       madonuko <mado@fyralabs.com>, Owen Zimmerman <owen@fyralabs.com>
BuildSystem:    terra_cargo
BuildRequires:  cargo-rpm-macros
BuildRequires:  cargo4rpm

%description
%{summary}

%files
%license %{_datadir}/licenses/%name/LICENSE
%license LICENSE.dependencies
%doc README.md
%{_bindir}/jellyfin-rpc

%install -a
install -Dpm644 %SOURCE1 %{buildroot}%{_datadir}/licenses/%{name}/LICENSE

%changelog
* Mon Dec 28 2026 Owen Zimmerman <owen@fyralabs.com> - 1.3.5-2
- Switch to terra_cargo BuildSystem

* Thu Aug 15 2024 madonuko <mado@fyralabs.com> - 1.2.2-1
- Initial package
