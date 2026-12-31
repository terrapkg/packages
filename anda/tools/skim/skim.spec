%global crate skim

Name:                   %{crate}
Version:                6.0.1
Release:                1%{?dist}
Summary:                Fuzzy Finder in rust
SourceLicense:          MIT
License:                ((MIT OR Apache-2.0) AND Unicode-3.0) AND (0BSD OR Apache-2.0) AND (0BSD OR MIT OR Apache-2.0) AND (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR GPL-2.0-only) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND (BSD-2-Clause OR Apache-2.0) AND (BSD-3-Clause OR Apache-2.0) AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (MIT OR Apache-2.0 OR Zlib) AND (MIT OR Apache-2.0) AND (MIT OR Zlib OR Apache-2.0) AND (Unlicense OR MIT) AND (Zlib OR Apache-2.0 OR MIT) AND 0BSD AND Apache-2.0 AND MIT AND Zlib
URL:                    https://crates.io/crates/skim
Source0:                %{terra_crates_source}
BuildSystem:            terra_cargo
BuildRequires:          terra-cargo-rpm-macros
BuildRequires:          pkgconfig(openssl)
BuildRequires:          cargo4rpm
Packager:               Owen Zimmerman <owen@fyralabs.com>

%description
%{summary}.

%prep -a
%pkg_completion -BzfN sk

# See upstream justfile
%install -a
mkdir -p %{buildroot}%{_mandir}/man1
mkdir -p %{buildroot}%{bash_completions_dir}
mkdir -p %{buildroot}%{zsh_completions_dir}
mkdir -p %{buildroot}%{fish_completions_dir}
mkdir -p %{buildroot}%{nushell_completions_dir}

%{buildroot}%{_bindir}/sk --man          > %{buildroot}%{_mandir}/man1/sk.1
%{buildroot}%{_bindir}/sk --shell bash   > %{buildroot}%{bash_completions_dir}/sk
%{buildroot}%{_bindir}/sk --shell zsh    > %{buildroot}%{zsh_completions_dir}/_sk
%{buildroot}%{_bindir}/sk --shell fish   > %{buildroot}%{fish_completions_dir}/sk.fish
%{buildroot}%{_bindir}/sk --shell nushell > %{buildroot}%{nushell_completions_dir}/sk.nu

%files
%doc README.md
%license LICENSE LICENSE.dependencies
%{_bindir}/sk
%{_mandir}/man1/sk.1*

%changelog
* Tue Dec 15 2026 Owen Zimmerman <owen@fyralabs.com> - 5.9.0-1
- Initial commit
