Name:           atlas
Version:        0.17.3
Release:        1%{?dist}
Summary:        nim package cloner that manages an isolated workspace
License:        MIT
URL:            https://github.com/nim-lang/atlas
Source0:		%{url}/archive/refs/tags/%{version}.tar.gz
BuildSystem:    nimble
BuildRequires:  nimble
BuildRequires:  nim

%description
%{summary}.

%install
install -Dm755 bin/atlas     %{buildroot}%{_bindir}/atlas
install -Dm755 bin/atlas-run %{buildroot}%{_bindir}/atlas-run

%files
%doc readme.md
%license license.txt
%{_bindir}/atlas
%{_bindir}/atlas-run

%changelog
* Thu Dec 10 2026 Owen Zimmerman <owen@fyralabs.com> - 0.17.1-1
- Initial commit
