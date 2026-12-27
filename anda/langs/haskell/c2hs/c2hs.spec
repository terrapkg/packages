Name:           c2hs
Version:        0.28.8
Release:        1%{?dist}
Summary:        C->Haskell FFI tool that gives some cross-language type safety

SourceLicense:  GPL-2.0-only
License:        %{sourcelicense} AND BSD-2-Clause AND BSD-3-Clause
URL:            https://hackage.haskell.org/package/c2hs
Source0:        https://hackage.haskell.org/package/%{name}-%{version}/%{name}-%{version}.tar.gz
Source1:        cabal.project.freeze

BuildSystem:    terra_cabal
BuildOption(prep): -f %{SOURCE1}

BuildRequires:  anda-srpm-macros
BuildRequires:  %{cabal_buildrequires}

Packager:       Cypress Reed <cypress@fyralabs.com>

%description
C->Haskell assists in the development of Haskell bindings to C libraries.
It extracts interface information from C header files and generates Haskell
code with foreign imports and marshaling. Unlike writing foreign imports by
hand (or using hsc2hs), this ensures that C functions are imported with the
correct Haskell types.

%install -a
%{cabal_license_online} > LICENSE.dependencies
mkdir -p %{buildroot}%{_mandir}/man1/
install -m 644 -p -t %{buildroot}%{_mandir}/man1/ ./doc/man1/c2hs.1

%files
%license COPYING
%doc AUTHORS ChangeLog README
%{_bindir}/%{name}
%{_mandir}/man1/c2hs.1*

%changelog
* Sun Dec 27 2026 Cypress Reed <cypress@fyralabs.com>
- Initial package
