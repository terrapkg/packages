%global buildforkernels akmod
%global debug_package %{nil}

%global commit 2a40d24d9253298b3b7a7098e07895e72fef291c
%global commitdate 20261116
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global modulename zenergy

%global commonname zenergy
%global dkmsname dkms-%{modulename}

Name:           %{modulename}-kmod
Version:        1.0^%{commitdate}git.%{shortcommit}
Release:        3%{?dist}
Summary:        Exposes the energy counters that are reported via the Running Average Power Limit (RAPL) Model-specific Registers (MSRs) via the hardware monitor (HWMON) sysfs interface
License:        GPL-2.0
URL:            https://github.com/BoukeHaarsma23/zenergy
Source0:        %{url}/archive/%{commit}.tar.gz#/%{modulename}-%{shortcommit}.tar.gz
# AMD only makes x86_64 CPUs, They literally invented x86_64.
ExclusiveArch:  x86_64
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  kmodtool

Requires:       akmods
Requires:       %{modulename} = %{?epoch:%{epoch}:}%{version}
Requires:       %{modulename}-akmod-modules = %{?epoch:%{epoch}:}%{version}
Requires:       help2man
Requires:       kernel-devel
Conflicts:      dkms-%{modulename}
Packager:       Cappy Ishihara <cappy@fyralabs.com>

Source1:        com.github.zenergy.metainfo.xml
%if !0%{?kernels:1}
BuildRequires:  sed
BuildRequires:  systemd-rpm-macros
%endif

%{expand:%(kmodtool --target %{_target_cpu} --repo terrapkg.com --kmodname %{modulename} %{?buildforkernels:--%{buildforkernels}} %{?kernels:--for-kernels "%{?kernels}"} 2>/dev/null) }

%description
Based on AMD_ENERGY driver, but with some jiffies added so non-root users can read it safely.
Exposes the energy counters that are reported via the Running Average Power Limit (RAPL) Model-specific Registers (MSRs)
via the hardware monitor (HWMON) sysfs interface.

# Akmods rebuilds with kernels defined; do not rebuild or reinstall userspace packages.
%if !0%{?kernels:1}
%package -n %{commonname}
Summary:        Exposes the energy counters that are reported via the Running Average Power Limit (RAPL) Model-specific Registers (MSRs) via the hardware monitor (HWMON) sysfs interface
License:        GPL-2.0
Requires:       %{commonname}-kmod = %{?epoch:%{epoch}:}%{version}
Provides:       %{commonname}-kmod-common = %{?epoch:%{epoch}:}%{version}
BuildArch:      noarch
Requires:       (%{commonname}-akmod-modules = %{?epoch:%{epoch}:}%{version}-%{release} if akmod-%{modulename})

%description -n %{commonname}
Based on AMD_ENERGY driver, but with some jiffies added so non-root users can read it safely.
Exposes the energy counters that are reported via the Running Average Power Limit (RAPL) Model-specific Registers (MSRs)
via the hardware monitor (HWMON) sysfs interface.

%package -n %{commonname}-akmod-modules
Summary:       Modules for Akmods
Requires:      %{commonname}-kmod = %{?epoch:%{epoch}:}%{version}
BuildArch:     noarch

%description -n %{commonname}-akmod-modules
Akmods modules for the akmod-%{commonname} package.

%package -n %{dkmsname}
Summary:        Exposes the energy counters that are reported via the Running Average Power Limit (RAPL) Model-specific Registers (MSRs) via the hardware monitor (HWMON) sysfs interface
License:        GPL-2.0
Requires:       %{modulename} = %{?epoch:%{epoch}:}%{version}
Provides:       %{dkmsname}-kmod-common = %{?epoch:%{epoch}:}%{version}
Requires:       dkms
Requires:       help2man
Conflicts:      akmod-%{modulename}

Provides:       %{modulename}-kmod = %{?epoch:%{epoch}:}%{version}-%{release}

%description -n %{dkmsname}
Based on AMD_ENERGY driver, but with some jiffies added so non-root users can read it safely.
Exposes the energy counters that are reported via the Running Average Power Limit (RAPL) Model-specific Registers (MSRs)
via the hardware monitor (HWMON) sysfs interface.
%endif

%prep
# error out if there was something wrong with kmodtool
%{?kmodtool_check}

# print kmodtool output for debugging purposes:
kmodtool --target %{_target_cpu} --repo terrapkg.com --kmodname %{modulename} %{?buildforkernels:--%{buildforkernels}} %{?kernels:--for-kernels "%{?kernels}"} 2>/dev/null

%autosetup -p1 -n %{commonname}-%{commit}

find . -type f -name '*.c' -exec sed -i "s/#VERSION#/%{version}/" {} \+

for kernel_version  in %{?kernel_versions} ; do
  mkdir _kmod_build_${kernel_version%%___*}
  find . -mindepth 1 -maxdepth 1 ! -name '_kmod_build_*' -exec cp -a -t _kmod_build_${kernel_version%%___*} {} +
done

%if !0%{?kernels:1}
# Zenergy has no concrete version, but upstream says "1.0" in their documentation
/usr/bin/sed -nE 's/@VERSION@/%{version}/g' dkms.conf > %{commonname}.conf

# Zenergy has no concrete version, but upstream says "1.0" in their documentation
/usr/bin/sed -i 's/@VERSION@/%{version}/g' dkms.conf
%endif

%build
for kernel_version  in %{?kernel_versions} ; do
  make V=1 %{?_smp_mflags} -C ${kernel_version##*___} M=${PWD}/_kmod_build_${kernel_version%%___*} VERSION=v%{version} modules
done

%install
for kernel_version in %{?kernel_versions}; do
 mkdir -p %{buildroot}%{kmodinstdir_prefix}/${kernel_version%%___*}/%{kmodinstdir_postfix}/
 install -D -m 755 _kmod_build_${kernel_version%%___*}/zenergy.ko %{buildroot}%{kmodinstdir_prefix}/${kernel_version%%___*}/%{kmodinstdir_postfix}/
 chmod a+x %{buildroot}%{kmodinstdir_prefix}/${kernel_version%%___*}/%{kmodinstdir_postfix}/zenergy.ko
done
%{?akmod_install}

%if !0%{?kernels:1}
mkdir -p %{buildroot}%{_usrsrc}/%{modulename}-%{version}
cp -fr ./ %{buildroot}%{_usrsrc}/%{modulename}-%{version}/

install -Dm644 %{SOURCE1} %{buildroot}%{_datadir}/metainfo/com.github.zenergy.metainfo.xml

# Akmods modules
install -Dm644 %{commonname}.conf -t %{buildroot}%{_modulesloaddir}
%endif

%if !0%{?kernels:1}
%files -n %{commonname}
%license LICENSE
%doc README.md
%{_datadir}/metainfo/com.github.zenergy.metainfo.xml

%files -n %{commonname}-akmod-modules
%{_modulesloaddir}/%{commonname}.conf

%post -n %{dkmsname}
dkms add -m %{modulename} -v %{version} -q --rpm_safe_upgrade || :
# Rebuild and make available for the currently running kernel:
dkms build -m %{modulename} -v %{version} -q || :
dkms install -m %{modulename} -v %{version} -q --force || :

%files -n %{dkmsname}
%{_usrsrc}/%{modulename}-%{version}
%license LICENSE
%doc README.md
%endif

%changelog
* Sat Dec 12 2026 Kyle Gospodnetich <me@kylegospodneti.ch> - 1.0^20261116git.2a40d24-3
- Combined akmod and dkms packages into single build
