%global __cabal_semaphore 0

Name:           elm
Version:        0.19.3
Release:        2%{?dist}
Summary:        A delightful language for reliable webapps
URL:            https://elm-lang.org
Source0:        https://github.com/elm/compiler/archive/refs/tags/%{version}.tar.gz
Source1:        cabal.project.freeze
SourceLicense:  BSD-3-Clause
License:        %{sourcelicense} AND BSD-2-Clause AND CC0-1.0 AND MIT

BuildSystem:    terra_cabal
BuildOption(prep): -f %{SOURCE1}

BuildRequires:  gcc-c++
BuildRequires:  terra-cabal-rpm-macros
BuildRequires:  %{cabal_buildrequires}
BuildRequires:  zlib-ng-compat-devel

Packager:       Jamie Murphy <hello@itsjamie.dev>

%description
%summary.

%install -a
%{cabal_license_online} > LICENSE.dependencies

%files
%{_bindir}/elm
%license LICENSE LICENSE.dependencies
%doc README.md

%changelog
* Sun Dec 27 2026 Cypress Reed <cypress@fyralabs.com> 0.19.3-2
- switch to cabal buildsystem, remove obsolete patch

* Sun Aug 16 2026 Jamie Murphy <hello@itsjamie.dev> - 0.19.2-1
- Initial Commit
