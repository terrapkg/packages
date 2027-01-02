Name:           oxlint
Version:        1.100.0
Release:        1%{?dist}
Summary:        A high-performance linter for JavaScript and TypeScript built on the Oxc compiler stack
SourceLicense:  Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND ISC AND MIT
License:        ((Apache-2.0 OR MIT) AND BSD-3-Clause) AND ((MIT OR Apache-2.0) AND Unicode-3.0) AND (0BSD OR MIT OR Apache-2.0) AND (Apache-2.0 AND ISC) AND (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR GPL-2.0-only) AND (Apache-2.0 OR ISC OR MIT) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND Apache-2.0 AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND (BSD-3-Clause AND MIT) AND (BSD-3-Clause OR MIT) AND BSD-3-Clause AND CDLA-Permissive-2.0 AND ISC AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (MIT OR Apache-2.0) AND (MIT OR Zlib OR Apache-2.0) AND MIT-0 AND MIT AND Unicode-3.0 AND (Unlicense OR MIT) AND Zlib
URL:            https://oxc.rs/docs/guide/usage/linter
Source0:        https://github.com/oxc-project/oxc/archive/refs/tags/%{name}_v%{version}.tar.gz
BuildRequires:  cargo-rpm-macros
%if "%{toolchain}" == "clang"
BuildRequires:  clang
%else
BuildRequires:  gcc
BuildRequires:  gcc-c++
%endif
BuildRequires:  cmake
BuildRequires:  terra-cargo-rpm-macros
Packager:       Gilver E. <roachy@fyralabs.com>

%description
Oxlint (/oʊ-ɛks-lɪnt/) is a high-performance linter
for JavaScript and TypeScript built on the Oxc compiler stack.

%package        devel
Summary:        Development libraries for %{name}
Requires:       %{name} = %{evr}

%description    devel
Development libraries for %{name}.

%prep
%autosetup -n oxc-%{name}_v%{version}
%cargo_prep_online

%build
%{cargo_build -f allocator} --package %{name}

%install
%terra_cargo_install
%{cargo_license_online -f allocator -- --package %{name}} > LICENSE.dependencies

%files
%license LICENSE
%license THIRD-PARTY-LICENSE
%license LICENSE.dependencies
%doc README.md
%doc apps/%{name}/CHANGELOG.md
%{_bindir}/%{name}

%files devel
%{_libdir}/lib%{name}.so

%changelog
* Sun Dec 20 2026 Gilver E. <roachy@fyralabs.com> - 1.98.0-1
- Initial package
