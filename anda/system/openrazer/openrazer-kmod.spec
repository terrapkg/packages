%global buildforkernels akmod
%global debug_package %{nil}
%global modulename openrazer

%global commonname openrazer

Name:           %{modulename}-kmod
Version:        3.12.5
Release:        3%{?dist}
Summary:        Kernel modules (kmod) for Razer devices
License:        GPL-2.0-or-later
URL:            https://openrazer.github.io
Packager:       Kyle Gospodnetich <me@kylegospodneti.ch>
Source0:        https://github.com/openrazer/openrazer/releases/download/v%{version}/%{modulename}-%{version}.tar.xz
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  kmodtool
BuildRequires:  elfutils-libelf-devel
Requires:       akmods
Requires:       %{modulename} = %{?epoch:%{epoch}:}%{version}
Requires:       kernel-devel
Conflicts:      dkms-%{modulename}
Conflicts:      openrazer-kernel-modules-dkms

Source1:        openrazer-sysusers.conf
%if !0%{?kernels:1}
BuildRequires:  python3-devel
BuildRequires:  python3dist(pip)
BuildRequires:  python3dist(setuptools)
BuildRequires:  python3dist(wheel)
BuildRequires:  systemd-rpm-macros
%endif

%{expand:%(kmodtool --target %{_target_cpu} --repo terrapkg.com --kmodname %{modulename} %{?buildforkernels:--%{buildforkernels}} %{?kernels:--for-kernels "%{?kernels}"} 2>/dev/null) }

%description
Kernel drivers for Razer devices, providing the razerkbd, razermouse,
razerkraken and razeraccessory modules used by the OpenRazer daemon.

# Akmods rebuilds with kernels defined; do not rebuild or reinstall userspace packages.
%if !0%{?kernels:1}
%package -n %{commonname}
Summary:        Open source driver and user-space daemon for managing Razer devices
License:        GPL-2.0-or-later
Requires:       %{commonname}-kmod = %{?epoch:%{epoch}:}%{version}
Provides:       %{commonname}-kmod-common = %{?epoch:%{epoch}:}%{version}
BuildArch:      noarch

%description -n %{commonname}
Common files for OpenRazer: the udev rules and the razer_mount helper that
bind Razer devices to the OpenRazer kernel drivers. Install openrazer-meta
for a complete, working setup.

%package -n %{commonname}-meta
Summary:        Meta package for installing all required OpenRazer packages
Requires:       %{commonname} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       %{commonname}-daemon = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       python3-%{commonname} = %{?epoch:%{epoch}:}%{version}-%{release}
BuildArch:      noarch

%description -n %{commonname}-meta
Meta package for installing all required OpenRazer packages.

%package -n %{commonname}-daemon
Summary:        OpenRazer service package
Requires:       %{commonname} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       python3-dbus
Requires:       python3-gobject
Requires:       python3-setproctitle
Requires:       python3-pyudev
Requires:       python3-daemonize
Requires:       xautomation
Provides:       razer-daemon = %{version}-%{release}
Obsoletes:      razer-daemon < %{version}-%{release}
BuildArch:      noarch

%description -n %{commonname}-daemon
Userspace daemon that abstracts access to the kernel driver. Provides a DBus
service for applications to use.

%package -n     python3-%{commonname}
Summary:        OpenRazer Python library
Requires:       %{commonname}-daemon = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       python3-dbus
Requires:       python3-gobject
Requires:       python3-numpy
Provides:       python3-razer = %{version}-%{release}
Obsoletes:      python3-razer < %{version}-%{release}
BuildArch:      noarch

%description -n python3-%{commonname}
Python library for accessing the daemon from Python.
%endif

%prep
# error out if there was something wrong with kmodtool
%{?kmodtool_check}

# print kmodtool output for debugging purposes:
kmodtool --target %{_target_cpu} --repo terrapkg.com --kmodname %{modulename} %{?buildforkernels:--%{buildforkernels}} %{?kernels:--for-kernels "%{?kernels}"} 2>/dev/null

%autosetup -p1 -n %{modulename}-%{version}

for kernel_version in %{?kernel_versions}; do
    cp -a driver _kmod_build_${kernel_version%%___*}
done

%build
for kernel_version in %{?kernel_versions}; do
    %make_build -C "${kernel_version##*___}" M=${PWD}/_kmod_build_${kernel_version%%___*} modules
done

%if !0%{?kernels:1}
pushd daemon
%pyproject_wheel
popd

pushd pylib
%pyproject_wheel
popd
%endif

%install
for kernel_version in %{?kernel_versions}; do
    mkdir -p %{buildroot}%{kmodinstdir_prefix}/${kernel_version%%___*}/%{kmodinstdir_postfix}/
    install -D -m 755 _kmod_build_${kernel_version%%___*}/*.ko \
        %{buildroot}%{kmodinstdir_prefix}/${kernel_version%%___*}/%{kmodinstdir_postfix}/
    chmod a+x %{buildroot}%{kmodinstdir_prefix}/${kernel_version%%___*}/%{kmodinstdir_postfix}/*.ko
done
%{?akmod_install}

%if !0%{?kernels:1}
# udev rules, the razer_mount helper and the AppStream metadata
make udev_install appstream_install DESTDIR=%{buildroot} PREFIX=%{_prefix}

# The openrazer-daemon entrypoint, razer.conf.example, the DBus activation
# file, the systemd user unit and the manpages. Not parallelised because
# install-resources and install-systemd share the "service" target.
make -C daemon install-resources install-systemd manpages \
    DESTDIR=%{buildroot} PREFIX=%{_prefix}

# Installs both wheels built above and fixes up the daemon's shebang
%pyproject_install

install -Dpm644 %{SOURCE1} %{buildroot}%{_sysusersdir}/%{commonname}.conf
%endif

%if !0%{?kernels:1}
%pre -n %{commonname}
%sysusers_create_compat %{SOURCE1}

%files -n %{commonname}
%license LICENSES/GPL-2.0-or-later.txt
%doc README.md
%{_udevrulesdir}/99-razer.rules
%{_prefix}/lib/udev/razer_mount
%{_sysusersdir}/%{commonname}.conf
%{_datadir}/metainfo/io.github.openrazer.openrazer.metainfo.xml

%files -n %{commonname}-meta

%files -n %{commonname}-daemon
%{_bindir}/openrazer-daemon
%{python3_sitelib}/openrazer_daemon/
%{python3_sitelib}/openrazer_daemon-%{version}.dist-info/
%{_datadir}/openrazer/
%{_datadir}/dbus-1/services/org.razer.service
%{_prefix}/lib/systemd/user/openrazer-daemon.service
%{_mandir}/man5/razer.conf.5*
%{_mandir}/man8/openrazer-daemon.8*

%files -n       python3-%{commonname}
%{python3_sitelib}/openrazer/
%{python3_sitelib}/openrazer-%{version}.dist-info/
%endif

%changelog
* Sat Dec 12 2026 Kyle Gospodnetich <me@kylegospodneti.ch> - 3.12.5-3
- Combined akmod and dkms packages into single build

* Mon Aug 31 2026 Kyle Gospodnetich <me@kylegospodneti.ch> - 3.12.4-1
- Initial package
