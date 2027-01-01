Name:           spade
Version:        0.21.0
Release:        1%{?dist}
Summary:        Hardware description language inspired by modern software languages
SourceLicense:  EUPL-1.2 AND (MIT OR Apache-2.0)
License:        (%{sourcelicense}) AND (0BSD OR MIT OR Apache-2.0) AND Apache-2.0 AND (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR MIT) AND ((Apache-2.0 OR MIT) AND BSD-3-Clause) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND BSD-3-Clause AND bzip2-1.0.6 AND (CC0-1.0 OR MIT-0) AND (CC0-1.0 OR MIT-0 OR Apache-2.0) AND MIT AND (MIT OR Apache-2.0) AND ((MIT OR Apache-2.0) AND Unicode-3.0) AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (MIT OR Zlib OR Apache-2.0) AND MPL-2.0 AND Unicode-3.0 AND (Unlicense OR MIT) AND Zlib AND (Zlib OR Apache-2.0 OR MIT)
URL:            https://spade-lang.org
Source:         https://codeberg.org/spade-lang/spade/archive/v%{version}.tar.gz
BuildRequires:  terra-cargo-rpm-macros
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  pkgconfig(openssl)
Packager:       Cypress Reed <cypress@fyralabs.com>

%description
Compiler and documentation for Spade, a hardware description language
inspired by modern software languages.

%package language-server
Summary:        Language server for the Spade HDL
Requires:       %{name} = %{evr}

%description language-server
Language server for the Spade hardware description language.

%prep
%autosetup -n %{name}
%cargo_prep_online

%build
%cargo_build -- -p spade-lang -p spade-language-server -p spadedoc
%cargo_license_summary_online
%{cargo_license_online} > LICENSE.dependencies

%install
install -Dm755 target/rpm/spade %{buildroot}%{_bindir}/spade
install -Dm755 target/rpm/spadedoc %{buildroot}%{_bindir}/spadedoc
install -Dm755 target/rpm/spade-language-server %{buildroot}%{_bindir}/spade-language-server

%files
%doc README.md CHANGELOG.md
%license LICENSE-EUPL-1.2.txt LICENSE-MIT.txt LICENSE-APACHE2.0.txt LICENSE.dependencies
%{_bindir}/spade
%{_bindir}/spadedoc

%files language-server
%{_bindir}/spade-language-server

%changelog
* Thu Dec 17 2026 Cypress Reed <cypress@fyralabs.com> - 0.21.0-1
- Initial package
