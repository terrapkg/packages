%global buildforkernels akmod
%global debug_package %{nil}
%global commit e52f5e8f1da6aac7063358ec85514d603e51e44e
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global commit_date 20261201
%global modulename intel-ipu6
# Actual "release" version, currently unused as the release versions are back and forth on if on if they use 1.0.0 or 1.0.1
%global ver 1.0.1

%global commonname intel-ipu6-drivers
%global dkmsname dkms-%{modulename}

Name:           %{modulename}-kmod
Summary:        Akmods module for %{modulename}
Epoch:          1
Version:        0^%{commit_date}git.%{shortcommit}
Release:        2%{?dist}
License:        GPL-2.0-or-later
URL:            https://github.com/intel/ipu6-drivers
Source0:        https://github.com/intel/ipu6-drivers/archive/%{commit}/ipu6-drivers-%{shortcommit}.tar.gz
BuildRequires:  elfutils-libelf-devel
BuildRequires:  gcc
BuildRequires:  kmodtool
Requires:       %{modulename}-kmod-common = %{?epoch:%{epoch}:}%{version}
Requires:       akmods
Requires:       akmod-intel-usbio
%if 0%{?fedora} <= 43 || 0%{?rhel} <= 10
Provides:       %{name} = %{commit_date}.%{shortcommit}-%{release}
Provides:       akmod-%{modulename} = %{commit_date}.%{shortcommit}-%{release}
%endif

Source1:        %{dkmsname}.conf
%if !0%{?kernels:1}
BuildRequires:  systemd-rpm-macros
%endif

%{expand:%(kmodtool --target %{_target_cpu} --repo terrapkg.com --kmodname %{modulename} %{?buildforkernels:--%{buildforkernels}} %{?kernels:--for-kernels "%{?kernels}"} 2>/dev/null) }

%description
This package enables the Intel IPU6 image processor.

# Akmods rebuilds with kernels defined; do not rebuild or reinstall userspace packages.
%if !0%{?kernels:1}
%package -n %{commonname}
Summary:        Common files for Intel IPU6 drivers
License:        GPL-2.0-or-later
Requires:       ipu6-camera-bins
Requires:       intel-ipu6-kmod = %{?epoch:%{epoch}:}%{version}
Provides:       intel-ipu6-kmod-common = %{?epoch:%{epoch}:}%{version}-%{release}
BuildArch:      noarch

%description -n %{commonname}
Common files for the Intel IPU6 camera drivers.

%package -n %{dkmsname}
Summary:        DKMS module for %{modulename}
License:        GPL-2.0-or-later

Requires:       %{modulename}-kmod-common = %{?epoch:%{epoch}:}%{version}
Requires:       dkms
Requires:       dkms-intel-usbio
BuildArch:      noarch
Provides:       %{modulename}-kmod = %{?epoch:%{epoch}:}%{version}-%{release}
Conflicts:      akmod-%{modulename}

%description -n %{dkmsname}
This package enables the Intel IPU6 image processor.
%endif

%prep
# Error out if there was something wrong with kmodtool:
%{?kmodtool_check}
# Print kmodtool output for debugging purposes:
kmodtool  --target %{_target_cpu}  --repo terrapkg.com --kmodname %{name} %{?buildforkernels:--%{buildforkernels}} %{?kernels:--for-kernels "%{?kernels}"} 2>/dev/null

%autosetup -p1 -n ipu6-drivers-%{commit}
patch -p1 -i patches/*.patch
rm -fr dkms.conf .github

for kernel_version in %{?kernel_versions}; do
    mkdir _kmod_build_${kernel_version%%___*}
    cp -fr drivers include Makefile _kmod_build_${kernel_version%%___*}
done

%if !0%{?kernels:1}
rm -fr patch* .github

cp -f %{SOURCE1} dkms.conf
%endif

%build
for kernel_version in %{?kernel_versions}; do
    pushd _kmod_build_${kernel_version%%___*}/
        %make_build -C "${kernel_version##*___}" M=$(pwd) VERSION="v%{version}" modules
    popd
done

%install
for kernel_version in %{?kernel_versions}; do
    # Print out modules that are getting built:
    find _kmod_build_${kernel_version%%___*} -name "*.ko"
    mkdir -p %{buildroot}/%{kmodinstdir_prefix}/${kernel_version%%___*}/%{kmodinstdir_postfix}/
    install -p -m 0755 \
        _kmod_build_${kernel_version%%___*}/drivers/media/i2c/*.ko \
        _kmod_build_${kernel_version%%___*}/drivers/media/pci/intel/ipu6/psys/*.ko \
        %{buildroot}/%{kmodinstdir_prefix}/${kernel_version%%___*}/%{kmodinstdir_postfix}/
done
%{?akmod_install}

%if !0%{?kernels:1}
# Create empty tree:
mkdir -p %{buildroot}%{_usrsrc}/%{modulename}-%{version}/
cp -fr * %{buildroot}%{_usrsrc}/%{modulename}-%{version}/
%endif

%if !0%{?kernels:1}
%files -n %{commonname}
%license LICENSE
%doc README.md
%doc SECURITY.md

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
* Sat Dec 12 2026 Kyle Gospodnetich <me@kylegospodneti.ch> - 1:0^20261201git.e52f5e8-2
- Combined akmod and dkms packages into single build

* Thu Apr 24 2025 Gilver E. <rockgrub@disroot.org>
- Initial package
