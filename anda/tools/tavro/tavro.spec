# tavro is what the cabal macros in terra-cabal-rpm-macros use for licenses,
# so it brings its own copy of the bits it needs instead of depending on them
%global ghc_version 9.12
%global __ghc ghc-%{ghc_version}
%global __ghc_pkg ghc-pkg-%{ghc_version}
%global cabal_home %{?builddir}%{!?builddir:%{_builddir}}/.cabal-home
%global cabal_plan dist-newstyle/cache/plan.json
%global __cabal /usr/bin/env CABAL_DIR=%{cabal_home} LANG=C.UTF-8 /usr/bin/cabal
%global __tavro /usr/bin/env CABAL_DIR=%{cabal_home} LANG=C.UTF-8 %{buildroot}%{_bindir}/tavro

# ghc does its own optimizing and links everything statically, so rpm's LTO, hardening specs and package notes just get in the way
%global debug_package %{nil}
%global _lto_cflags %{nil}
%global __brp_strip_lto %{nil}
%global _hardened_ldflags %{nil}
%undefine _package_note_flags
%undefine _annotated_build

%global ghc_options %{lua:
  local opts = { "-fobject-determinism", "-optl-Wl,-z,now" }
  for flag in rpm.expand("%{build_cflags}"):gmatch("%S+") do
    if not flag:match("^%-g") then table.insert(opts, "-optc" .. flag) end
  end
  for flag in rpm.expand("%{build_ldflags}"):gmatch("%S+") do
    table.insert(opts, "-optl" .. flag)
  end
  print(table.concat(opts, " "))
}

Name:           tavro
Version:        0.1.1.2
Release:        2%{?dist}
Summary:        Identify SPDX licenses by their text
SourceLicense:  GPL-3.0-or-later AND CC-BY-3.0
License:        (%sourcelicense) AND BSD-2-Clause AND BSD-3-Clause AND GPL-3.0-or-later AND ISC AND MIT
URL:            https://github.com/FyraLabs/tavro
Source0:        https://hackage.haskell.org/package/%{name}-%{version}/%{name}-%{version}.tar.gz
Source1:        cabal.project.freeze
Packager:       Cypress Reed <cypress@fyralabs.com>

BuildRequires:  cabal-install
BuildRequires:  ghc%{ghc_version}
BuildRequires:  help2man
BuildRequires:  terra-cabal-rpm-macros

%description
tavro tells which SPDX licenses a file is, or has in it, by matching it
against the SPDX license list's templates.

%package bash-completion
Summary:        Bash completion for %{name}
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       bash-completion
Supplements:    (%{name} and bash-completion)
BuildArch:      noarch

%description bash-completion
Bash command line completion support for %{name}.

%package fish-completion
Summary:        Fish completion for %{name}
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       fish
Supplements:    (%{name} and fish)
BuildArch:      noarch

%description fish-completion
Fish command line completion support for %{name}.

%package zsh-completion
Summary:        Zsh completion for %{name}
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       zsh
Supplements:    (%{name} and zsh)
BuildArch:      noarch

%description zsh-completion
Zsh command line completion support for %{name}.

%prep
%autosetup -p1

rm -rf %{cabal_home}
mkdir -p %{cabal_home}
cat > %{cabal_home}/config <<'EOF'
repository hackage.haskell.org
  url: https://hackage.haskell.org/
EOF

[ -f cabal.project ] || echo 'packages: .' > cabal.project
cat > cabal.project.local <<'EOF'
with-compiler: %{__ghc}
with-hc-pkg: %{__ghc_pkg}
jobs: %{_smp_build_ncpus}
semaphore: True
tests: False
benchmarks: False
documentation: False
executable-stripping: False
library-stripping: False

package *
  ghc-options: %{ghc_options}
EOF

update_log="$(%{__cabal} update -w %{__ghc} hackage.haskell.org)"
echo "$update_log"

%if %{defined cabal_regenerate_freeze}
# cabalfreeze (terra-cabal-freeze) sets this to make a new freeze, so it has to keep working here too
index_state='%{cabal_regenerate_freeze}'
if [ "$index_state" = HEAD ]; then
  index_state="$(echo "$update_log" | sed -nE 's/^The index-state is set to ([^ ]+)[.]$/\1/p')"
fi
rm -f cabal.project.freeze
echo "index-state: hackage.haskell.org $index_state" >> cabal.project.local
%{__cabal} freeze

# the GHC boot packages come with the compiler, so pinning their exact versions just breaks on the next ghc update
for pkg_id in $(%{__ghc_pkg} list --global --simple-output); do
  sed -i -E "s/any[.]${pkg_id%%-*} ==${pkg_id##*-}(,|$)/any.${pkg_id%%-*} installed\1/" cabal.project.freeze
done
%else
install -pm644 %{SOURCE1} cabal.project.freeze
echo 'reject-unconstrained-dependencies: all' >> cabal.project.local
# cabal prints a Downloading and a Downloaded line for every package, so only the Downloaded one is kept
( set -o pipefail; %{__cabal} build --only-download exe:tavro | sed '/^Downloading /d' )
%endif

%build
%{__cabal} build exe:tavro

%install
install -Dpm755 "$(%{__cabal} list-bin exe:tavro)" %{buildroot}%{_bindir}/tavro

%{__tavro} --cabal . > LICENSE.dependencies
%{__tavro} --cabal --preamble .

%{__tavro} --bash-completion-script %{_bindir}/tavro > tavro.bash
%{__tavro} --zsh-completion-script %{_bindir}/tavro > _tavro
%{__tavro} --fish-completion-script %{_bindir}/tavro > tavro.fish
install -Dpm644 tavro.bash %{buildroot}%{bash_completions_dir}/tavro
install -Dpm644 _tavro %{buildroot}%{zsh_completions_dir}/_tavro
install -Dpm644 tavro.fish %{buildroot}%{fish_completions_dir}/tavro.fish

help2man -N -n "Identify SPDX licenses by their text" %{buildroot}%{_bindir}/tavro -o tavro.1
install -Dpm644 tavro.1 %{buildroot}%{_mandir}/man1/tavro.1

%check
%{__tavro} LICENSE data/LICENSE

%files
%license LICENSE data/LICENSE LICENSE.dependencies
%doc README.md CHANGELOG.md
%{_bindir}/tavro
%{_mandir}/man1/tavro.1*

%files bash-completion
%{bash_completions_dir}/tavro

%files fish-completion
%{fish_completions_dir}/tavro.fish

%files zsh-completion
%{zsh_completions_dir}/_tavro

%changelog
* Thu Dec 10 2026 Cypress Reed <cypress@fyralabs.com>
- Define the cabal bits in the spec instead of using anda-srpm-macros

* Fri Nov 27 2026 Cypress Reed <cypress@fyralabs.com>
- Initial package
