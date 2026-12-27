Name:           fourmolu
Version:        0.21.1.0
Release:        2%{?dist}
Summary:        A formatter for Haskell source code

SourceLicense:  BSD-3-Clause
License:        %{sourcelicense} BSD-2-Clause AND ISC AND MIT
URL:            https://hackage.haskell.org/package/fourmolu
Source0:        https://hackage.haskell.org/package/%{name}-%{version}/%{name}-%{version}.tar.gz
Source1:        cabal.project.freeze

BuildSystem:    terra_cabal
BuildOption(prep): -f %{SOURCE1}

BuildRequires:  anda-srpm-macros
BuildRequires:  help2man
BuildRequires:  %{cabal_buildrequires}

Packager:       Cypress Reed <cypress@fyralabs.com>

%description
Fourmolu is a formatter for Haskell source code. It is a fork of Ormolu that
allows configuring its formatting style.

%pkg_completion -Bfz

%install -a
%{cabal_license_online} > LICENSE.dependencies

mkdir -p %{buildroot}{%{bash_completions_dir},%{fish_completions_dir},%{zsh_completions_dir}}
%{buildroot}%{_bindir}/%{name} --bash-completion-script %{name} | sed s/filenames/default/ > %{buildroot}%{bash_completions_dir}/%{name}
%{buildroot}%{_bindir}/%{name} --fish-completion-script %{name} > %{buildroot}%{fish_completions_dir}/%{name}.fish
%{buildroot}%{_bindir}/%{name} --zsh-completion-script %{name} | sed s/filenames/default/ > %{buildroot}%{zsh_completions_dir}/_%{name}

mkdir -p %{buildroot}%{_mandir}/man1/
help2man --no-info %{buildroot}%{_bindir}/%{name} > %{buildroot}%{_mandir}/man1/%{name}.1

rm -r %{buildroot}%{ghclibdir}/lib

%files
%license LICENSE.md LICENSE.dependencies
%doc CHANGELOG.md README.md
%{_bindir}/%{name}
%{_mandir}/man1/%{name}.1*

%changelog
* Wed Nov 18 2026 Cypress Reed <cypress@fyralabs.com>
- Initial package
