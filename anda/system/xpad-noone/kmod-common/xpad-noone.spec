%global commit f5b82c75932dd99d5041e25b6de2a58d3cd2a076
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global commitdate 20261218
%global ver 1.0
%global _description %{expand:
This is the original upstream xpad driver from the Linux kernel with support for XBox One controllers removed. If you are running the xone driver you may have to replace the xpad kernel module with this one to retain the functionality of XBox and XBox 360 controllers.}

Name:          xpad-noone
Version:       %{ver}^%{commitdate}git.%{shortcommit}
Release:       5%{?dist}
License:       GPL-2.0-or-later
Summary:       xpad driver with support for XBox One controllers removed
URL:           https://github.com/forkymcforkface/xpad-noone
Source0:       %{url}/archive/%{commit}/%{name}-%{commit}.tar.gz#/%{name}-%{shortcommit}.tar.gz
BuildRequires: sed
BuildRequires: systemd-rpm-macros
Provides:      %{name}-kmod-common = %{?epoch:%{epoch}:}%{version}
Requires:      (akmod-%{name} = %{?epoch:%{epoch}:}%{version} or dkms-%{name} = %{?epoch:%{epoch}:}%{version})
Conflicts:     xow <= 0.5
Obsoletes:     xow <= 0.5
BuildArch:     noarch
Packager:      Gilver E. <roachy@fyralabs.com>

%description %_description

%package      akmod-modules
Summary:      Modules for Akmods
Requires:     %{name}-kmod = %{?epoch:%{epoch}:}%{version}
BuildArch:    noarch

%description   akmod-modules
Akmods modules for the akmod-%{name} package.

%prep
%autosetup -n %{name}-%{commit}
/usr/bin/sed -nE '/^BUILT_MODULE_NAME/{s@^.+"(.+)"@\1@; s|-|_|g; p}' dkms.conf > %{name}.conf

%build

%install
install -Dm644 %{name}.conf -t %{buildroot}%{_modulesloaddir}

%files
%doc README.md
%license LICENSE

%files akmod-modules
%{_modulesloaddir}/%{name}.conf

%changelog
* Fri Dec 18 2026 Kev <36553759+forkymcforkface@users.noreply.github.com> - 1.0^20261218git.f5b82c7-5
- Switch upstream to forkymcforkface/xpad-noone

* Sat Jun 27 2026 Jan200101 <sentrycraft123@gmail.com> - 1.0^20260627git.da247eb-4
- Update package to use updated fork

* Fri Mar 07 2025 Gilver E. <rockgrub@disroot.org>
- Initial package
