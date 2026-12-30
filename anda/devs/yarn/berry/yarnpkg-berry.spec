%bcond bootstrap 0

Name:          yarnpkg-berry
Version:       4.19.0
Release:       3%{?dist}
Summary:       Active development version of Yarn
License:       BSD-2-Clause
URL:           https://yarnpkg.com
Source0:       https://github.com/yarnpkg/berry/archive/refs/tags/@yarnpkg/cli/%{version}.tar.gz
Patch0:        setup-ts-cache.patch
BuildRequires: anda-srpm-macros
BuildRequires: nodejs
BuildRequires: nodejs-packaging
BuildRequires: terra-yarn-rpm-macros
%if %{with bootstrap}
BuildRequires: yarnpkg
%else
BuildRequires: %{name}
%endif
Provides:      yarn-berry
Conflicts:     yarnpkg
BuildArch:     noarch
Packager:      Gilver E. <roachy@fyralabs.com>

%description
The next, actively developed version of Yarn.

%package       doc
Summary:       Extra documentation and contributor guides for Yarn Berry

%description   doc
This package contains extra doc files as well as contributor material for Yarn Berry.

%prep
%autosetup -p1 -n berry--yarnpkg-cli-%{version}

%build
%{__yarn} build:cli

%install
install -Dpm755 packages/yarnpkg-cli/bundles/yarn.js -t %{buildroot}%{nodejs_sitelib}/yarn/bin

%{__mkdir_p} %{buildroot}%{_bindir}
for bin in yarn yarnpkg; do
   %{__ln_s}fr %{nodejs_sitelib}/yarn/bin/yarn.js %{buildroot}%{_bindir}/$bin
done

%files
%license LICENSE.md
%license CODEOWNERS
%doc README.md
%doc CHANGELOG.md
%doc SECURITY.md
%{_bindir}/yarn
%{_bindir}/yarnpkg
%{nodejs_sitelib}/yarn/

%files doc
%doc CODE_OF_CONDUCT.md
%doc CONTRIBUTING.md
%doc HISTORY.md
%doc GOVERNANCE.md

%changelog
* Mon Dec 21 2026 Gilver E. <rockgrub@disroot.org> - 4.19.0-3
- Ubootstrap build
* Mon Dec 21 2026 Gilver E. <rockgrub@disroot.org> - 4.19.0-2
- Trim down installed files
- Bootstrap build for 45
* Sun Nov 23 2025 Gilver E. <rockgrub@disroot.org> - 4.12.0-3
- First build without bootstrap
* Thu Nov 20 2025 Gilver E. <rockgrub@disroot.org> - 4.11.0-1
- Initial build
