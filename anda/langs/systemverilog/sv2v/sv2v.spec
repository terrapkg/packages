# upstream master dropped all the upper bounds, but 0.0.13.1 still caps base <4.20
%global cabal_project_extra allow-newer: sv2v:*

Name:           sv2v
Version:        0.0.13.1
Release:        2%{?dist}
Summary:        SystemVerilog to Verilog conversion

SourceLicense:  BSD-3-Clause
License:        %{sourcelicense} AND BSD-2-Clause
URL:            https://hackage.haskell.org/package/sv2v
Source0:        https://hackage.haskell.org/package/%{name}-%{version}/%{name}-%{version}.tar.gz
Source1:        cabal.project.freeze

BuildSystem:    terra_cabal
BuildOption(prep): -f %{SOURCE1}

BuildRequires:  terra-cabal-rpm-macros
BuildRequires:  %{cabal_buildrequires}

Packager:       Cypress Reed <cypress@fyralabs.com>

%description
A tool for converting SystemVerilog to Verilog. Originally forked from the
Verilog parser found at https://github.com/tomahawkins/verilog.

%install -a
%{cabal_license_online} > LICENSE.dependencies

%files
%license LICENSE LICENSE.dependencies NOTICE
%doc CHANGELOG.md README.md
%{_bindir}/%{name}

%changelog
* Sun Dec 27 2026 Cypress Reed <cypress@fyralabs.com>
- Move to cabal buildsystem

* Fri Nov 6 2026 Cypress Reed <cypress@fyralabs.com>
- initial package
