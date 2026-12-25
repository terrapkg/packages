%global ver 1.2.0
%global commit fe0711d603008688ef60497d0e5f295d8331a1a0
%global commit_date 20261018
%global shortcommit %(c=%{commit}; echo ${c:0:7})

Name:           dragon-drop
Version:        %{ver}^%{commit_date}git.%{shortcommit}
Release:        1%{?dist}
Summary:        Simple drag-and-drop source/sink for X or Wayland
# dragon.c is GPL-3.0-or-later. The man page and bash completion carry the
# same license through the project LICENCE file.
License:        GPL-3.0-or-later
URL:            https://github.com/mwh/dragon
Source0:        %{url}/archive/%{commit}/dragon-%{commit}.tar.gz
Packager:       Utkarsh Verma <hi@utkarshverma.com>

BuildRequires:  anda-srpm-macros
BuildRequires:  bash
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(gtk+-3.0)

%description
dragon is a lightweight drag-and-drop source and target for X and Wayland.
It opens a small window so files can be dragged into programs that expect
drag-and-drop, and it can also accept dropped files and print their paths.

Upstream names the program dragon. This package installs the binary as
dragon-drop, matching the name used by other distributions.

%pkg_completion -B

%prep
%autosetup -n dragon-%{commit}

%build
%make_build NAME=%{name}

%install
%make_install NAME=%{name} PREFIX=%{_prefix}

%check
%{buildroot}%{_bindir}/%{name} --version
%{buildroot}%{_bindir}/%{name} --help >/dev/null
bash -n %{buildroot}%{bash_completions_dir}/%{name}

%files
%license LICENCE
%doc README
%{_bindir}/%{name}
%{_mandir}/man1/%{name}.1*

%changelog
* Fri Dec 25 2026 Utkarsh Verma <hi@utkarshverma.com> - 1.2.0^20261018git.fe0711d-1
- Initial package
