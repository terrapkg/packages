%undefine __brp_mangle_shebangs

%global crate mise

%global _pkg_extra_ldflags -fPIE

Name:           mise
Version:        2026.12.23
Release:        1%{?dist}
Summary:        Front-end to your dev env

SourceLicense:  MIT
License:        ((Apache-2.0 OR MIT) AND BSD-3-Clause) AND ((MIT OR Apache-2.0) AND Unicode-3.0) AND (0BSD OR MIT OR Apache-2.0) AND Apache-2.0 AND (Apache-2.0 AND ISC) AND (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR ISC OR MIT) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND BSD-2-Clause AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND BSD-3-Clause AND (CC0-1.0 OR Apache-2.0 OR Apache-2.0 WITH LLVM-exception) AND (CC0-1.0 OR MIT-0 OR Apache-2.0) AND CDLA-Permissive-2.0 AND ISC AND (ISC AND (Apache-2.0 OR ISC)) AND (ISC AND (Apache-2.0 OR ISC) AND OpenSSL) AND MIT AND (MIT OR Apache-2.0) AND (MIT OR Apache-2.0 OR Apache-2.0 WITH LLVM-exception) AND (MIT OR Apache-2.0 OR BSD-1-Clause) AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (MIT OR Apache-2.0 OR Zlib) AND (MIT OR Zlib OR Apache-2.0) AND MPL-2.0 AND Unicode-3.0 AND (Unlicense OR MIT) AND Zlib AND (Zlib OR Apache-2.0 OR MIT) AND bzip2-1.0.6
URL:            https://crates.io/crates/mise
Source:         %{terra_crates_source}
Source1:        https://raw.githubusercontent.com/jdx/mise/main/man/man1/mise.1
Source2:        https://raw.githubusercontent.com/jdx/mise/main/completions/mise.bash
Source3:        https://raw.githubusercontent.com/jdx/mise/main/completions/mise.fish
Source4:        https://raw.githubusercontent.com/jdx/mise/main/completions/_mise
Packager:       madonuko <mado@fyralabs.com>
BuildSystem:    terra_cargo
BuildRequires:  cmake
BuildRequires:  terra-cargo-rpm-macros
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  cargo4rpm

%description
%{summary}.

%package -n %crate-bash-completion
Summary:        Bash completion for %crate
Requires:       %{crate} = %{version}-%{release}
Requires:       bash-completion
Requires:       usage
Supplements:    (%{crate} and bash-completion)

%description -n %crate-bash-completion
Bash command line completion support for %{crate}.

%package -n %crate-fish-completion
Summary:        Fish completion for %{crate}
Requires:       %{crate} = %{version}-%{release}
Requires:       fish
Requires:       usage
Supplements:    (%{crate} and fish)

%description -n %crate-fish-completion
Fish command line completion support for %{crate}.

%package -n %crate-zsh-completion
Summary:        Zsh completion for %{crate}
Requires:       %{crate} = %{version}-%{release}
Requires:       zsh
Requires:       usage
Supplements:    (%{crate} and zsh)

%description -n %crate-zsh-completion
Zsh command line completion support for %{crate}.

%files -n %crate-bash-completion
%bash_completions_dir/mise.bash

%files -n %crate-fish-completion
%fish_completions_dir/mise.fish

%files -n %crate-zsh-completion
%zsh_completions_dir/_mise

%install -a
install -Dm644 %SOURCE1 %buildroot%_mandir/man1/mise.1
install -Dm644 %SOURCE2 %buildroot%bash_completions_dir/mise.bash
install -Dm644 %SOURCE3 %buildroot%fish_completions_dir/mise.fish
install -Dm644 %SOURCE4 %buildroot%zsh_completions_dir/_mise

%files
%license LICENSE LICENSE.dependencies
%license src/assets/bash_zsh_support/LICENSE
%doc README.md
%{_bindir}/mise
%_mandir/man1/mise.1.gz

%changelog
* Mon Dec 28 2026 Owen Zimmerman <owen@fyralabs.com> - 2026.12.21-2
- Switch to terra_cargo BuildSystem

* Fri Dec 20 2024 madonuko <mado@fyralabs.com> - 2024.12.14-1
- Initial package
