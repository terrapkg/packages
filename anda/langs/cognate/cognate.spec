%global commit bcd9a304ec70cf496f3c234a1121773dabb7af48
%global commit_date 20260803
%global shortcommit %(c=%{commit}; echo ${c:0:7})

Name:           cognate
Version:        0~%{commit_date}git.%{shortcommit}
Release:        1%{?dist}
Summary:        Human readable quasi-concatenative programming language
URL:            https://github.com/cognate-lang/cognate
Source0:        %{url}/archive/%{commit}/cognate-%{commit}.tar.gz
License:        BSD-2-Clause
BuildRequires:  make
BuildRequires:  gcc
BuildRequires:  bison
BuildRequires:  flex
BuildRequires:  xxd

Packager:       Owen Zimmerman <owen@fyralabs.com>

%description
%{summary}.

%prep
%autosetup -C

%build
%make_build

%install
install -Dm755 cognac %{buildroot}%{_bindir}/cognac

%files
%doc README.md
%license LICENSE
%{_bindir}/cognac

%changelog
* Sun Dec 13 2026 Owen Zimmerman <owen@fyralabs.com> - 0~20260803git.bcd9a30
- Initial commit
