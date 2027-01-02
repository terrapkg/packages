Name:           oglyad
Version:        0.1.7.1
Release:        2%{?dist}
Summary:        Repository metadata and health checker for Terra

SourceLicense:  GPL-3.0-or-later
License:        %{sourcelicense} AND BSD-2-Clause AND BSD-3-Clause AND (BSD-3-Clause AND MIT AND ISC) AND ISC AND MIT
URL:            https://hackage.haskell.org/package/oglyad
Source0:        https://hackage.haskell.org/package/%{name}-%{version}/%{name}-%{version}.tar.gz
Source1:        cabal.project.freeze

BuildSystem:    terra_cabal
BuildOption(prep): -f %{SOURCE1}

BuildRequires:  terra-cabal-rpm-macros
BuildRequires:  %{cabal_buildrequires}
BuildRequires:  help2man
BuildRequires:  pkgconfig(zlib)

Packager:       Cypress Reed <cypress@fyralabs.com>

%description
Oglyad checks a terrapkg/packages checkout against Terra's published repodata
and upstream releases. it reports packages that never got built, stale builds,
upstream version drift, broken update.rhai scripts, and overlap with Fedora.\

%install -a
%cabal_license_preamble_online
%{cabal_license_online} > LICENSE.dependencies

set noclobber
mkdir -p %{buildroot}%{bash_completions_dir}
mkdir -p %{buildroot}%{fish_completions_dir}
mkdir -p %{buildroot}%{zsh_completions_dir}
%{buildroot}%{_bindir}/%{name} --bash-completion-script %{name} | sed s/filenames/default/ > %{buildroot}%{bash_completions_dir}/%{name}
%{buildroot}%{_bindir}/%{name} --fish-completion-script %{name} > %{buildroot}%{fish_completions_dir}/%{name}.fish
%{buildroot}%{_bindir}/%{name} --zsh-completion-script %{name} | sed s/filenames/default/ > %{buildroot}%{zsh_completions_dir}/_%{name}

mkdir -p %{buildroot}%{_mandir}/man1/
help2man --no-info --no-discard-stderr %{buildroot}%{_bindir}/%{name} > %{buildroot}%{_mandir}/man1/%{name}.1

%pkg_completion -Bfz

%files
%license LICENSE LICENSE.dependencies
%doc CHANGELOG.md README.md
%{_bindir}/%{name}
%{_mandir}/man1/%{name}.1*

%changelog
* Tue Dec 22 2026 Cypress Reed <cypress@fyralabs.com> - 0.1.7.1-2
- Switch to cabal buildsystem

* Mon Nov 09 2026 Cypress Reed <cypress@fyralabs.com> - 0.1.1.0-1
- initial package
