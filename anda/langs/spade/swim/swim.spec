%global debug_package %{nil}

Name:           swim
Version:        0.21.0
Release:        1%{?dist}
Summary:        Build system and package manager for the Spade HDL
SourceLicense:  EUPL-1.2
License:        %{sourcelicense} AND ((Apache-2.0 OR MIT) AND BSD-3-Clause) AND ((MIT OR Apache-2.0) AND Unicode-3.0) AND (0BSD OR MIT OR Apache-2.0) AND (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND (CC0-1.0 OR MIT-0 OR Apache-2.0) AND (CC0-1.0 OR MIT-0) AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (MIT OR Apache-2.0) AND (MIT OR Zlib OR Apache-2.0) AND (Unlicense OR MIT) AND (Zlib OR Apache-2.0 OR MIT) AND Apache-2.0 AND BSD-3-Clause AND MIT AND MPL-2.0 AND Unicode-3.0 AND Zlib AND bzip2-1.0.6
URL:            https://codeberg.org/spade-lang/swim
Source:         %{url}/archive/v%{version}.tar.gz
BuildSystem:    terra_cargo
BuildRequires:  cargo-rpm-macros
BuildRequires:  cargo4rpm
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(openssl)
# swim clones the Spade compiler and builds it with cargo for each project
Requires:       cargo
Requires:       git-core
Recommends:     icestorm
Recommends:     iverilog
Recommends:     nextpnr
Recommends:     trellis
Recommends:     verilator
Recommends:     yosys
Packager:       Cypress Reed <cypress@fyralabs.com>

%description
Swim is a batteries-included build system and package manager for the Spade
hardware description language.

%pkg_completion -Befz

%install -a
for sh in bash elvish fish zsh; do
  %{buildroot}%{_bindir}/swim completions $sh > swim.$sh
done
install -Dm644 swim.bash %{buildroot}%{bash_completions_dir}/swim
install -Dm644 swim.elvish %{buildroot}%{elvish_completions_dir}/swim.elv
install -Dm644 swim.fish %{buildroot}%{fish_completions_dir}/swim.fish
install -Dm644 swim.zsh %{buildroot}%{zsh_completions_dir}/_swim

%files
%doc README.md CHANGELOG.md
%license LICENSE.txt LICENSE.dependencies
%{_bindir}/swim

%changelog
* Thu Dec 17 2026 Cypress Reed <cypress@fyralabs.com> - 0.21.0-1
- Initial package
