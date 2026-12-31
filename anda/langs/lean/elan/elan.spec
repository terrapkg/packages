Name:           elan
Version:        4.5.0
Release:        2%{?dist}
Summary:        The Lean version manager
SourceLicense:  Apache-2.0 AND MIT
License:	((MIT OR Apache-2.0) AND Unicode-3.0) AND (0BSD OR MIT OR Apache-2.0) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND (BSD-3-Clause AND BSD-2-Clause) AND (CC0-1.0 OR MIT-0 OR Apache-2.0) AND (CC0-1.0 OR MIT-0) AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (MIT OR Apache-2.0) AND (MIT OR Zlib OR Apache-2.0) AND (Unlicense OR MIT) AND Apache-2.0 AND BSD-3-Clause AND MIT AND Unicode-3.0 AND Zlib AND bzip2-1.0.6
URL:            https://github.com/leanprover/elan
Source:         %{url}/archive/refs/tags/v%{version}.tar.gz
BuildSystem:    terra_cargo
BuildRequires:  terra-cargo-rpm-macros
BuildRequires:	cargo4rpm
BuildRequires:	perl
BuildRequires:	pkgconfig(libcurl)
BuildRequires:	pkgconfig(libzstd)
BuildRequires:	pkgconfig(openssl)

Packager:       Owen Zimmerman <owen@fyralabs.com>

%description
%{summary}.

%files
%doc README.md
%license LICENSE LICENSE.dependencies
%{_bindir}/elan-init

%changelog
* Thu Dec 10 2026 Owen Zimmerman <owen@fyralabs.com> - 4.5.0-1
- Initial commit
