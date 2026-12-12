%global buildforkernels akmod
%global debug_package %{nil}
%global commit 8f22aca95f3426f93fff0cd84f4962635ffddcfc
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global commit_date 20261103
%global modulename intel-usbio

%global commonname intel-usbio
%global dkmsname dkms-%{modulename}

Name:           %{modulename}-kmod
Summary:        Kernel drivers for the USBIO Extension
Version:        0^%{commit_date}git.%{shortcommit}
Release:        2%{?dist}
License:        GPL-2.0-only
URL:            https://github.com/intel/usbio-drivers
Source0:        %{url}/archive/%{commit}.tar.gz#/usbio-drivers-%{shortcommit}.tar.gz
BuildRequires:  elfutils-libelf-devel
BuildRequires:  gcc
BuildRequires:  kmodtool
Requires:       %{modulename}-kmod-common = %{?epoch:%{epoch}:}%{version}
Requires:       akmods
Requires:       akmod-intel-ipu6
Packager:       Gilver E. <roachy@fyralabs.com>

Source1:        %{dkmsname}.conf
%if !0%{?kernels:1}
BuildRequires:  anda-srpm-macros
BuildRequires:  systemd-rpm-macros
%endif

%{expand:%(kmodtool --target %{_target_cpu} --repo terrapkg.com --kmodname %{modulename} %{?buildforkernels:--%{buildforkernels}} %{?kernels:--for-kernels "%{?kernels}"} 2>/dev/null) }

%description
This package enables USBIO Extension drivers on Intel Alder Lake, Raptor Lake, Meteor Lake and Lunar Lake platforms.

# Akmods rebuilds with kernels defined; do not rebuild or reinstall userspace packages.
%if !0%{?kernels:1}
%package -n %{commonname}
Summary:       Common files for the USBIO drivers
License:       GPL-2.0-only
Provides:      intel-usbio-kmod-common = %{evr}
Requires:      intel-ipu6-kmod-common
BuildArch:     noarch

%description -n %{commonname}
This package contains the common files for the UBSIO kernel modules.

%package -n %{dkmsname}
Summary:    Kernel drivers for the USBIO Extension
License:    GPL-2.0-only

Requires:   dkms
Requires:   dkms-intel-ipu6
BuildArch:  noarch
Provides:       %{modulename}-kmod = %{?epoch:%{epoch}:}%{version}-%{release}
Conflicts:      akmod-%{modulename}

%description -n %{dkmsname}
This package enables USBIO Extension drivers on Intel Alder Lake, Raptor Lake, Meteor Lake and Lunar Lake platforms.
%endif

%prep
# error out if there was something wrong with kmodtool
%{?kmodtool_check}

# print kmodtool output for debugging purposes:
kmodtool  --target %{_target_cpu} --repo terrapkg.com --kmodname %{modulename} %{?buildforkernels:--%{buildforkernels}} %{?kernels:--for-kernels "%{?kernels}"} 2>/dev/null

%autosetup -p1 -n usbio-drivers-%{commit}
rm -fr .github

for kernel_version in %{?kernel_versions} ; do
  cp -a ./* _kmod_build_${kernel_version%%___*}
done

%if !0%{?kernels:1}
rm -fr .github

cp -f %{SOURCE1} dkms.conf
%endif

%build
for kernel_version in %{?kernel_versions} ; do
  make -C ${kernel_version##*___} M=${PWD}/_kmod_build_${kernel_version%%___*} modules
done

%if !0%{?kernels:1}
# Hi, I'm empty.
%endif

%install
for kernel_version in %{?kernel_versions}; do
  mkdir -p %{buildroot}%{kmodinstdir_prefix}/${kernel_version%%___*}/%{kmodinstdir_postfix}/drivers/gpio/
  mkdir -p %{buildroot}%{kmodinstdir_prefix}/${kernel_version%%___*}/%{kmodinstdir_postfix}/drivers/i2c/busses/
  mkdir -p %{buildroot}%{kmodinstdir_prefix}/${kernel_version%%___*}/%{kmodinstdir_postfix}/drivers/mfd/
  install -m 755 _kmod_build_${kernel_version%%___*}/drivers/gpio/*.ko %{buildroot}%{kmodinstdir_prefix}/${kernel_version%%___*}/%{kmodinstdir_postfix}/drivers/gpio/
  install -m 755 _kmod_build_${kernel_version%%___*}/drivers/i2c/busses/*.ko %{buildroot}%{kmodinstdir_prefix}/${kernel_version%%___*}/%{kmodinstdir_postfix}/drivers/i2c/busses/
  install -m 755 _kmod_build_${kernel_version%%___*}/drivers/mfd/*.ko %{buildroot}%{kmodinstdir_prefix}/${kernel_version%%___*}/%{kmodinstdir_postfix}/drivers/mfd/
  install -m 755 _kmod_build_${kernel_version%%___*}/*.ko %{buildroot}%{kmodinstdir_prefix}/${kernel_version%%___*}/%{kmodinstdir_postfix}
done
%{?akmod_install}

%if !0%{?kernels:1}
# Create empty tree:
mkdir -p %{buildroot}%{_usrsrc}/%{modulename}-%{version}/
cp -fr * %{buildroot}%{_usrsrc}/%{modulename}-%{version}/

# Hi, I'm also empty!
%endif

%if !0%{?kernels:1}
%files -n %{commonname}
%doc README.md
%doc SECURITY.md
%license LICENSE.txt

%post -n %{dkmsname}
dkms add -m %{modulename} -v %{version} -q || :
# Rebuild and make available for the currently running kernel:
dkms build -m %{modulename} -v %{version} -q || :
dkms install -m %{modulename} -v %{version} -q --force || :

%preun -n %{dkmsname}
# Remove all versions from DKMS registry:
dkms remove -m %{modulename} -v %{version} -q --all || :

%files -n %{dkmsname}
%{_usrsrc}/%{modulename}-%{version}
%endif

%changelog
* Sat Dec 12 2026 Kyle Gospodnetich <me@kylegospodneti.ch> - 0^20261103git.8f22aca-2
- Combined akmod and dkms packages into single build

* Mon Jun 16 2025 Gilver E. <rockgrub@disroot.org> - 0^20250312git4fb690c
- Initial package
