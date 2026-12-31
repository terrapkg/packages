Name:           leangz
Version:        0.1.21
Release:        1%{?dist}
Summary:        Lean 4 .olean file (de)compressor
SourceLicense:  Apache-2.0
License:        %{sourcelicense} AND (Apache-2.0 OR MIT) AND (Apache-2.0 OR BSL-1.0) AND Zlib AND MIT AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (Unlicense OR MIT)
URL:            https://github.com/digama0/leangz
Source:         %{url}/archive/refs/tags/v%{version}.tar.gz
BuildSystem:    terra_cargo
BuildRequires:  terra-cargo-rpm-macros
BuildRequires:  cargo4rpm
BuildRequires:  pkgconfig(libzstd)
Packager:       Owen Zimmerman <owen@fyralabs.com>

%description
%{summary}.

%files
%license LICENSE LICENSE.dependencies
%{_bindir}/leangz
%{_bindir}/leantar

%changelog
* Wed Dec 09 2026 Owen Zimmerman <owen@fyralabs.com> - 0.1.21-1
- Initial commit
