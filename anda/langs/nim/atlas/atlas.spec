Name:           atlas
Version:        0.17.1
Release:        1%{?dist}
Summary:        nim package cloner that manages an isolated workspace
License:        MIT
URL:            https://github.com/nim-lang/atlas
Source0:		%{url}/archive/refs/tags/%{version}.tar.gz
BuildSystem:    nimble
BuildRequires:  nim

%description
%{summary}.

%install
ls -laH
ls -laH src
ls -laH bin

%files
%doc readme.md
%license license.txt
%{_bindir}/atlas

%changelog
* Thu Dec 10 2026 Owen-sz <owen@fyralabs.com> - 0.17.1-1
- Initial commit

