%define buildforkernels akmod
%global debug_package %{nil}
%global modulename hid-hori

%global commonname hid-hori
%global dkmsname dkms-%{modulename}

Name:           %{modulename}-kmod
Version:        1.1.0
Release:        2%{?dist}
Summary:        HORI Truck Control System kernel module
License:        GPL-2.0-only
URL:            https://github.com/LinuxGamesTV/hori_control_systems
Packager:       Kyle Gospodnetich <me@kylegospodneti.ch>
Source0:        %{url}/archive/refs/tags/%{version}.tar.gz
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  kmodtool
BuildRequires:  elfutils-libelf-devel
Requires:       akmods
Requires:       %{modulename} = %{?epoch:%{epoch}:}%{version}
Requires:       %{modulename}-akmod-modules = %{?epoch:%{epoch}:}%{version}
Conflicts:      dkms-%{modulename}

Source1:        %{dkmsname}.conf
Source2:        no-weak-modules.conf
%if !0%{?kernels:1}
BuildRequires:  systemd-rpm-macros
BuildRequires:  sed
%endif

%{expand:%(kmodtool --target %{_target_cpu} --repo terrapkg.com --kmodname %{name} %{?buildforkernels:--%{buildforkernels}} %{?kernels:--for-kernels "%{?kernels}"} 2>/dev/null)}

%description
Experimental Linux kernel module for the HORI Truck Control System wheel
and shifter, including force feedback and wheel settings via sysfs.
Requires Linux 6.12 or newer.

# Akmods rebuilds with kernels defined; do not rebuild or reinstall userspace packages.
%if !0%{?kernels:1}
%package -n %{commonname}
Summary:        HORI Truck Control System driver common files
License:        GPL-2.0-only
BuildArch:      noarch
Requires:       %{commonname}-kmod = %{?epoch:%{epoch}:}%{version}
Provides:       %{commonname}-kmod-common = %{?epoch:%{epoch}:}%{version}
Requires:       (%{commonname}-akmod-modules = %{?epoch:%{epoch}:}%{version}-%{release} if akmod-%{modulename})

%description -n %{commonname}
Experimental Linux kernel module for the HORI Truck Control System wheel
and shifter, including force feedback and wheel settings via sysfs.
This package contains the udev rules and documentation shared between the
akmod and DKMS variants.

%package -n %{commonname}-akmod-modules
Summary:       Modules for Akmods
Requires:      %{commonname}-kmod = %{?epoch:%{epoch}:}%{version}
BuildArch:     noarch

%description -n %{commonname}-akmod-modules
Akmods modules for the akmod-%{commonname} package.

%package -n %{dkmsname}
Summary:        HORI Truck Control System kernel module (DKMS)
License:        GPL-2.0-only
BuildArch:      noarch
Requires:       %{modulename} = %{?epoch:%{epoch}:}%{version}
Requires:       dkms
Requires:       gcc
Requires:       make
Requires:       kernel-devel >= 6.12
Requires(post): dkms
Requires(preun): dkms
Conflicts:      akmod-%{modulename}

Provides:       %{modulename}-kmod = %{?epoch:%{epoch}:}%{version}-%{release}

%description -n %{dkmsname}
Experimental Linux kernel module for the HORI Truck Control System wheel
and shifter, including force feedback and wheel settings via sysfs.
DKMS rebuilds the module on kernel upgrades. Requires Linux 6.12 or newer.
%endif

%prep
%{?kmodtool_check}
%autosetup -n hori_control_systems-%{version}

for kernel_version in %{?kernel_versions}; do
    mkdir _kmod_build_${kernel_version%%___*}
    cp -a Kbuild Makefile *.c *.h usbhid _kmod_build_${kernel_version%%___*}/
done

%if !0%{?kernels:1}
echo hid-hori > %{commonname}.conf

cp %{SOURCE1} dkms.conf
sed -i 's/__VERSION_STRING/%{version}/g' dkms.conf
%endif

%build
for kernel_version in %{?kernel_versions}; do
    %make_build -C "${kernel_version##*___}" \
        M="$PWD/_kmod_build_${kernel_version%%___*}" modules
done

%install
for kernel_version in %{?kernel_versions}; do
    install -Dpm644 _kmod_build_${kernel_version%%___*}/%{modulename}.ko \
        %{buildroot}%{kmodinstdir_prefix}/${kernel_version%%___*}/%{kmodinstdir_postfix}/%{modulename}.ko
done
%{?akmod_install}

%if !0%{?kernels:1}
install -d %{buildroot}%{_usrsrc}/%{modulename}-%{version}
cp -a Kbuild Makefile *.c *.h usbhid dkms.conf \
    %{buildroot}%{_usrsrc}/%{modulename}-%{version}/

%if 0%{?fedora}
install -Dpm644 %{SOURCE2} %{buildroot}%{_sysconfdir}/dkms/%{modulename}.conf
%endif

install -Dpm644 udev/99-hori-wheel.rules \
    %{buildroot}%{_udevrulesdir}/99-hori-wheel.rules
install -Dpm644 %{commonname}.conf %{buildroot}%{_modulesloaddir}/%{commonname}.conf
%endif

%if !0%{?kernels:1}
%files -n %{commonname}
%license LICENSE
%doc README.md
%{_udevrulesdir}/99-hori-wheel.rules

%files -n %{commonname}-akmod-modules
%{_modulesloaddir}/%{commonname}.conf

%post -n %{dkmsname}
dkms add -m %{modulename} -v %{version} --rpm_safe_upgrade || exit $?
dkms build -m %{modulename} -v %{version} || exit $?
dkms install -m %{modulename} -v %{version} --force

%preun -n %{dkmsname}
dkms remove -m %{modulename} -v %{version} --all --rpm_safe_upgrade

%files -n %{dkmsname}
%license LICENSE
%doc README.md
%{_usrsrc}/%{modulename}-%{version}/
%if 0%{?fedora}
%config(noreplace) %{_sysconfdir}/dkms/%{modulename}.conf
%endif
%endif

%changelog
* Sat Dec 12 2026 Kyle Gospodnetich <me@kylegospodneti.ch> - 1.1.0-2
- Combined akmod and dkms packages into single build

* Fri Nov 20 2026 Kyle Gospodnetich <me@kylegospodneti.ch> - 0.0.7staging-1
- Initial package
