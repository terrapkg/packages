Name:           kmonad
Version:        0.4.5
Release:        2%{?dist}
Summary:        An advanced keyboard manager

SourceLicense:  MIT
License:        %{sourcelicense}
URL:            https://hackage.haskell.org/package/%{name}
Source0:        https://github.com/%{name}/%{name}/archive/%{version}.tar.gz
Source1:        cabal.project.freeze

BuildSystem:    terra_cabal
BuildOption(prep): -f %{SOURCE1}

BuildRequires:  gcc-c++
BuildRequires:  anda-srpm-macros
BuildRequires:  %{cabal_buildrequires}

BuildRequires:  systemd-rpm-macros

Packager:       sadlerm <sad_lerm@hotmail.com>

%description
The Onion of Keyboard Management Tools, available on GNU/Linux, Windows, and MacOS!

%install -a
%{cabal_license_online} > LICENSE.dependencies
install -Dm644 startup/kmonad@.service -t %{buildroot}%{_unitdir}

%files
%license LICENSE LICENSE.dependencies
%doc README.md
%doc doc/faq.md doc/quick-reference.md
%{_bindir}/%{name}
%{_unitdir}/%{name}@.service
%doc %{_docdir}/ghc/html/libraries/kmonad-%{version}/

%changelog
* Sun Dec 27 2026 Cypress Reed <cypress@fyralabs.com>
- move to cabal build system

* Fri Jan 17 2025 sadlerm <sad_lerm@hotmail.com>
- Initial package
