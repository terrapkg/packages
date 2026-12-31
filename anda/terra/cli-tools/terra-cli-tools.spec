Name:           terra-cli-tools
Version:        0.3.13
Release:        2%{?dist}
Summary:        Helpful scripts for contributing to Terra
License:        AGPL-3.0-or-later
URL:            https://github.com/terrapkg/cli-tools
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz
Requires:       bash
BuildArch:      noarch
Packager:       Terra Packaging Team <terra@fyralabs.com>
Recommends:     podman
Recommends:     /usr/bin/tar
Recommends:     /usr/bin/which
Recommends:     /usr/bin/grep
Recommends:     /usr/bin/cp
Recommends:     git
Obsoletes:      terra-scripts <= 0.3.0-1

%description
%{summary}.

%package -n terra-maintainer-cli-tools
Summary:    Helpful scripts for maintaining Terra and its infrastructure
Requires:   %{name} = %{evr}
Requires:   /usr/bin/rg
Requires:   /usr/bin/cat
Requires:   /usr/bin/rm
Requires:   fish
Requires:   subatomic-cli
Requires:   python3
Requires:   dnf5
Requires:   rpm-build
Requires:   git
Requires:   anda
Requires:   gh
Requires:   jq

%description -n terra-maintainer-cli-tools
%{summary}.

%package -n terra-cabal-freeze
Summary:    Freeze a Terra project's cabal dependencies
Requires:   %{name} = %{evr}
Requires:   cabal-install
Requires:   ghc9.12
Requires:   rpmdevtools
Requires:   dnf5
Requires:   jq
Requires:   rpm-build
Requires:   anda-srpm-macros

%description -n terra-cabal-freeze
%{summary}.

%prep
%autosetup -n cli-tools-%{version}

%install
for script in *.sh; do
  install -Dm755 $script %{buildroot}%{_bindir}/${script%%.sh}
done
for script in *.fish; do
  install -Dm755 $script %{buildroot}%{_bindir}/${script%%.fish}
done
for script in *.py; do
  install -Dm755 $script %{buildroot}%{_bindir}/${script%%.py}
done
for config in *.conf; do
  install -Dm644 $config -t %{buildroot}%{_sysconfdir}/xdg/terra-scripts
done

%files
%doc README.md
%license LICENSE
%{_bindir}/format-license
%{_bindir}/ldd-dnf
%{_bindir}/changelog
%{_bindir}/getcommit
%{_bindir}/panda
%{_bindir}/icedtea-fetch
%{_bindir}/getsubmodules
%{_sysconfdir}/xdg/terra-scripts/changelog.conf
%{_bindir}/zig-fetch

%files -n terra-maintainer-cli-tools
%{_bindir}/backports
%{_bindir}/satm-grepdel
%{_bindir}/satm-rm-stdin
%{_bindir}/sync-branches
%{_bindir}/terra-subtree-build
%{_bindir}/terra_mass_rebuild
%{_bindir}/check-fedora-overlaps

%files -n terra-cabal-freeze
%{_bindir}/cabalfreeze

%changelog
* Sun Dec 27 2026 Gilver E. <roachy@fyralabs.com>
- Add zig-fetch.sh

* Mon Dec 07 2026 Cypress Reed <cypress@fyralabs.com>
- Move cabalfreeze to subpackage

* Mon Dec 07 2026 Cypress Reed <cypress@fyralabs.com>
- Add cabalfreeze.sh

* Sat Oct 03 2026 Cypress Reed <cypress@fyralabs.com>
- Add check-fedora-overlaps.py

* Fri Sep 25 2026 Owen Zimmerman <owen@fyralabs.com>
- Update for 0.3.0, change name to terra-cli-tools

* Wed Sep 23 2026 Owen Zimmerman <owen@fyralabs.com>
- Update for 0.2.3

* Fri May 29 2026 Jaiden Riordan <jade@fyralabs.com>
- Add panda.sh

* Sun May 24 2026 Its-J <jonah@fyralabs.com>
- Add getcommit.sh

* Sat May 23 2026 Its-J <jonah@fyralabs.com>
- Package terra-scripts
