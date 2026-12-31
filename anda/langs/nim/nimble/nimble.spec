%global submodule_vendor_bearssl                  38a5622be728fb083f6fe55c124502995b2f4e3d
%global submodule_vendor_checksums                f8f6bd34bfa3fe12c64b919059ad856a96efcba0
%global submodule_vendor_chronos                  dcd20011df38c0cb603382f3d626471de71d19df
%global submodule_vendor_httputils                f142cb2e8bd812dd002a6493b6082827bb248592
%global submodule_vendor_results                  b319652e98a198fa881ca70a76754c2dd6f09804
%global submodule_vendor_sat                      e63eaea8baf00bed8bcd5a29ffd8823abb265b39
%global submodule_vendor_stew                     83eb1157963b7f49351dbdd858355fa990bbe23c
%global submodule_vendor_zippy                    bcb8c1e1be6abb0a0e35a3c6040cdd9391cc993f
%global submodule_vendor_bearssl_bearssl_csources 7bea48e5e850ab4cafbe68d3765cdaba13a86d6f

Name:           nimble
Version:        0.28.1
Release:        1%{?dist}
Epoch:          1
Summary:        Package manager for the Nim programming language
SourceLicense:  BSD-3-Clause AND (Apache-2.0 AND MIT) AND MIT
License:        BSD-3-Clause
URL:            https://github.com/nim-lang/nimble
Source0:        %url/archive/refs/tags/v%version.tar.gz
Source1:        https://github.com/status-im/nim-bearssl/archive/%{submodule_vendor_bearssl}.tar.gz
Source2:        https://github.com/nim-lang/checksums/archive/%{submodule_vendor_checksums}.tar.gz
Source3:        https://github.com/status-im/nim-chronos/archive/%{submodule_vendor_chronos}.tar.gz
Source4:        https://github.com/status-im/nim-http-utils/archive/%{submodule_vendor_httputils}.tar.gz
Source5:        https://github.com/arnetheduck/nim-results/archive/%{submodule_vendor_results}.tar.gz
Source6:        https://github.com/nim-lang/sat/archive/%{submodule_vendor_sat}.tar.gz
Source7:        https://github.com/status-im/nim-stew/archive/%{submodule_vendor_stew}.tar.gz
Source8:        https://github.com/guzba/zippy/archive/%{submodule_vendor_zippy}.tar.gz
Source9:        https://github.com/status-im/BearSSL/archive/%{submodule_vendor_bearssl_bearssl_csources}.tar.gz
Source10:       nimble.1
# We use `nim` to get `nimble`… to build `nimble`
BuildRequires:  terra-nim-rpm-macros
BuildRequires:  %{name} <= %{evr}
BuildRequires:  git-core

%description
%summary.

%pkg_completion -Bz

%prep
%autosetup -S git
%submodule_setup vendor/bearssl
%submodule_setup vendor/checksums
%submodule_setup vendor/chronos
%submodule_setup vendor/httputils
%submodule_setup vendor/results
%submodule_setup vendor/sat
%submodule_setup vendor/stew
%submodule_setup vendor/zippy
%submodule_setup vendor/bearssl/bearssl/csources
%nim_prep

%build
%nim_build src/nimble

%install
install -Dpm755 src/nimble %buildroot%_bindir/nimble
install -Dpm644 -t%buildroot%_mandir/man1 %SOURCE10
install -Dpm644 nimble.bash-completion %buildroot%bash_completions_dir/nimble
install -Dpm644 nimble.zsh-completion %buildroot%zsh_completions_dir/_nimble

%files
%doc readme.markdown
%license license.txt
%_bindir/nimble
%_mandir/man1/nimble.1.gz
