%define __brp_mangle_shebangs_exclude_from ^/usr/src/.*$

%global crate zoi-rs
%global crate_version 1.44.0

Name:           zoi-rs
Version:        %(echo %crate_version | sed 's/-/~/g')
Release:        2%{?dist}
Summary:        Advanced Package Manager & Environment Orchestrator
SourceLicense:  Apache-2.0
License:        ((MIT OR Apache-2.0) AND Unicode-3.0) AND (0BSD OR MIT OR Apache-2.0) AND Apache-2.0 AND (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR ISC OR MIT) AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND BSD-3-Clause AND BSL-1.0 AND CDLA-Permissive-2.0 AND ISC AND (ISC AND (Apache-2.0 OR ISC)) AND (ISC AND (Apache-2.0 OR ISC) AND Apache-2.0 AND MIT AND BSD-3-Clause AND (Apache-2.0 OR ISC OR MIT) AND (Apache-2.0 OR ISC OR MIT-0)) AND LGPL-2.0-or-later AND (LGPL-3.0-or-later OR MPL-2.0) AND MIT AND (MIT OR Apache-2.0) AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (MIT OR Zlib OR Apache-2.0) AND MPL-2.0 AND MPL-2.0+ AND Unicode-3.0 AND (Unlicense OR MIT) AND Zlib AND bzip2-1.0.6
URL:            https://crates.io/crates/zoi-rs
Source0:        https://static.crates.io/crates/%{crate}/%{crate}-%{crate_version}.crate
Source1:        https://gitlab.com/zillowe/zillwen/zusty/zoi/-/raw/Prod-Release-%crate_version/LICENSE
BuildRequires:  cargo
BuildRequires:  gcc-c++
BuildRequires:  clang-devel
BuildRequires:  rpm_macro(cargo_install)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  perl(FindBin)
BuildRequires:  perl(IPC::Cmd)
BuildRequires:  perl(File::Compare)
BuildRequires:  perl(File::Copy)
BuildRequires:  perl(lib)
BuildRequires:  perl(Time::Piece)
Requires:       git
Obsoletes:      rust-zoi-rs-devel < %{evr}
Obsoletes:      rust-zoi-rs+default-devel < %{evr}
Packager:       madonuko <mado@fyralabs.com>

%description
Zoi is an advanced package manager and environment orchestrator, designed to
simplify package management and environment configuration across multiple
operating systems.

%pkg_completion -Befz zoi -n %{crate}

%prep
%autosetup -n %{crate}-%{crate_version}
%cargo_prep_online
cp %{S:1} .

%build
%cargo_build
%cargo_license_summary_online
%{cargo_license_online} > LICENSE.dependencies

%install
%terra_cargo_install

# skip powershell
"%buildroot%_bindir/zoi" generate-completions bash | install -Dm644 /dev/stdin %buildroot%bash_completions_dir/zoi
"%buildroot%_bindir/zoi" generate-completions elvish | install -Dm644 /dev/stdin %buildroot%elvish_completions_dir/zoi.elv
"%buildroot%_bindir/zoi" generate-completions fish | install -Dm644 /dev/stdin %buildroot%fish_completions_dir/zoi.fish
"%buildroot%_bindir/zoi" generate-completions zsh | install -Dm644 /dev/stdin %buildroot%zsh_completions_dir/_zoi

%files
%license LICENSE
%license LICENSE.dependencies
%doc README.md
%{_bindir}/zoi
%dnl %{_bindir}/zoi-mini

%changelog
* Wed Dec 30 2026 Owen Zimmerman <owen@fyralabs.com> - 1.43.0-2
- Ckean up spec
