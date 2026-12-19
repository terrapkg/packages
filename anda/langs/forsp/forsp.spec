%global commit 8b81fba32cb1036170f268f0b9131eddfdfecb65
%global commit_date 20260222
%global shortcommit %(c=%{commit}; echo ${c:0:7})

Name:           forsp
Version:        0^%{commit_date}git.%{shortcommit}
Release:        1%{?dist}
Summary:        Forth+Lisp Hybrid Lambda Calculus Language
License:        MIT
URL:            https://xorvoid.com/forsp.html
Source:         https://github.com/xorvoid/forsp/archive/%{commit}/forsp-%{commit}.tar.gz

BuildRequires:  make
BuildRequires:  gcc

Packager:       Owen Zimmerman <owen@fyralabs.com>

%description
Forsp is a hybrid language combining Forth and Lisp.

Forsp is a minimalist language.

%prep
%autosetup -C

%build
%{__cc} %{build_cflags} -std=c11 %{build_ldflags} -o forsp forsp.c

%install
install -Dm755 forsp %{buildroot}%{_bindir}/forsp

%files
%doc README.md
%license LICENSE
%{_bindir}/forsp

%changelog
* Sat Dec 12 2026 Owen Zimmerman <owen@fyralabs.com>
- Initial commit
