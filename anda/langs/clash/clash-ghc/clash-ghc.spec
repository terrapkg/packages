Name:           clash-ghc
Version:        1.10.4
Release:        1%{?dist}
Summary:        A functional hardware description language - GHC frontend
SourceLicense:  BSD-2-Clause
License:        %{sourcelicense} AND BSD-3-Clause AND ISC AND MIT
URL:            https://hackage.haskell.org/package/clash-ghc
Source0:        https://hackage.haskell.org/package/%{name}-%{version}/%{name}-%{version}.tar.gz
Source1:        cabal.project.freeze
BuildSystem:    terra_cabal
BuildOption(prep): -f %{SOURCE1}
BuildRequires:  terra-cabal-rpm-macros
BuildRequires:  %{cabal_buildrequires}

Provides:       clash = %{evr}
Provides:       clashi = %{evr}

Packager:       Cypress Reed <cypress@fyralabs.com>

%description
Clash Compiler binary using GHC/Haskell as a frontend.

%install -a
%cabal_license_preamble_online
%{cabal_license_online} > LICENSE.dependencies

%files
%doc README.md CHANGELOG.md
%license LICENSE LICENSE.dependencies
%{_bindir}/clashi
%{_bindir}/clash

%changelog
* Sat Nov 21 2026 Cypress Reed <cypress@fyralabs.com>
- Initial package
