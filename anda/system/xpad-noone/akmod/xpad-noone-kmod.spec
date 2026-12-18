%global commit f5b82c75932dd99d5041e25b6de2a58d3cd2a076
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global commitdate 20261218
%global ver 1.0
%global modulename xpad-noone
%global debug_package %{nil}
%global buildforkernels akmod
%global _description %{expand:
This is the original upstream xpad driver from the Linux kernel with support for XBox One controllers removed. If you are running the xone driver you may have to replace the xpad kernel module with this one to retain the functionality of XBox and XBox 360 controllers.}

Name:          %{modulename}-kmod
Version:       %{ver}^%{commitdate}git.%{shortcommit}
Release:       8%{?dist}
License:       GPL-2.0-or-later
Summary:       xpad driver with support for XBox One controllers removed
URL:           https://github.com/forkymcforkface/xpad-noone
Source0:       %{url}/archive/%{commit}/%{modulename}-%{commit}.tar.gz#/%{modulename}-%{shortcommit}.tar.gz
BuildRequires: gcc
BuildRequires: kmodtool
BuildRequires: make
BuildRequires: systemd-rpm-macros
Requires:      %{modulename} = %{?epoch:%{epoch}:}%{version}
Requires:      %{modulename}-akmod-modules
Requires:      akmods
Conflicts:     dkms-%{modulename}
Packager:      Gilver E. <roachy@fyralabs.com>

%{expand:%(kmodtool --target %{_target_cpu} --repo terrapkg.com --kmodname %{modulename} %{?buildforkernels:--%{buildforkernels}} %{?kernels:--for-kernels "%{?kernels}"} 2>/dev/null) }

%description %_description

%prep
%{?kmodtool_check}

kmodtool --target %{_target_cpu} --repo terrapkg.com --kmodname %{modulename} %{?buildforkernels:--%{buildforkernels}} %{?kernels:--for-kernels "%{?kernels}"} 2>/dev/null

%autosetup -c %{modulename}-%{commit}

for kernel_version  in %{?kernel_versions} ; do
  cp -a %{modulename}-%{commit} _kmod_build_${kernel_version%%___*}
done

%build
for kernel_version  in %{?kernel_versions} ; do
  make V=1 %{?_smp_mflags} -C ${kernel_version##*___} M=${PWD}/_kmod_build_${kernel_version%%___*} VERSION=v%{version} modules
done

%install
for kernel_version in %{?kernel_versions}; do
 mkdir -p %{buildroot}%{kmodinstdir_prefix}/${kernel_version%%___*}/%{kmodinstdir_postfix}/
 install -D -m 755 _kmod_build_${kernel_version%%___*}/%{modulename}.ko %{buildroot}%{kmodinstdir_prefix}/${kernel_version%%___*}/%{kmodinstdir_postfix}/
 chmod a+x %{buildroot}%{kmodinstdir_prefix}/${kernel_version%%___*}/%{kmodinstdir_postfix}/%{modulename}.ko
done
%{?akmod_install}

%changelog
* Fri Dec 18 2026 Kev <36553759+forkymcforkface@users.noreply.github.com> - 1.0^20261218git.f5b82c7-8
- Switch upstream to forkymcforkface/xpad-noone

* Sat Jun 27 2026 Jan200101 <sentrycraft123@gmail.com> - 1.0^20260627git.da247eb-7
- Update package to use updated fork

* Fri Mar 07 2025 Gilver E. <rockgrub@disroot.org>
- Initial package
