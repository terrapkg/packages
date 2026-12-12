%global buildforkernels akmod
%global debug_package %{nil}
%global modulename ayaneo-platform

%global appid com.github.ShadowBlip.ayaneo-platform
%global commonname ayaneo-platform
%global dkmsname dkms-%{modulename}

Name:           %{modulename}-kmod
Version:        0.3.5
Release:        2%{?dist}
Summary:        Platform driver for AYANEO x86 handhelds
License:        GPL-2.0-or-later
URL:            https://github.com/ShadowBlip/%{modulename}
Packager:       Kyle Gospodnetich <me@kylegospodneti.ch>
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz
ExclusiveArch:  x86_64
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  kmodtool
BuildRequires:  elfutils-libelf-devel

Requires:       akmods
Requires:       %{modulename} = %{?epoch:%{epoch}:}%{version}
Requires:       kernel-devel
Conflicts:      dkms-%{modulename}

Source1:        com.github.ShadowBlip.ayaneo-platform.metainfo.xml
%if !0%{?kernels:1}
BuildRequires:  sed
BuildRequires:  systemd-rpm-macros
%endif

%{expand:%(kmodtool --target %{_target_cpu} --repo terrapkg.com --kmodname %{modulename} %{?buildforkernels:--%{buildforkernels}} %{?kernels:--for-kernels "%{?kernels}"} 2>/dev/null)}

%description
Platform driver for AYANEO x86 handhelds, exposing RGB LED control and
bypass charging through sysfs.

# Akmods rebuilds with kernels defined; do not rebuild or reinstall userspace packages.
%if !0%{?kernels:1}
%package -n %{commonname}
Summary:        Platform driver for AYANEO x86 handhelds
License:        GPL-2.0-or-later
BuildArch:      noarch
Requires:       %{commonname}-kmod = %{?epoch:%{epoch}:}%{version}
Provides:       %{commonname}-kmod-common = %{?epoch:%{epoch}:}%{version}

%description -n %{commonname}
Platform driver for AYANEO x86 handhelds, exposing RGB LED control and
bypass charging through sysfs. This package contains common files shared
between the akmod and DKMS variants.

%package -n %{dkmsname}
Summary:        Platform driver for AYANEO x86 handhelds
License:        GPL-2.0-or-later
Requires:       %{modulename} = %{?epoch:%{epoch}:}%{version}
Requires:       dkms
Requires:       gcc
Requires:       make
Requires:       kernel-devel
Requires(post): dkms
Requires(preun): dkms
Conflicts:      akmod-%{modulename}

Provides:       %{modulename}-kmod = %{?epoch:%{epoch}:}%{version}-%{release}

%description -n %{dkmsname}
Platform driver for AYANEO x86 handhelds, exposing RGB LED control and
bypass charging through sysfs. DKMS rebuilds the module on kernel upgrades.
%endif

%prep
%{?kmodtool_check}
%autosetup -n %{commonname}-%{version}

for kernel_version in %{?kernel_versions}; do
    mkdir _kmod_build_${kernel_version%%___*}
    find . -mindepth 1 -maxdepth 1 ! -name '_kmod_build_*' -exec cp -a -t _kmod_build_${kernel_version%%___*} {} +
done

%if !0%{?kernels:1}
sed -i -e 's/^PACKAGE_VERSION=.*/PACKAGE_VERSION="%{version}"/' \
    -e 's|^DEST_MODULE_LOCATION\[0\]=.*|DEST_MODULE_LOCATION[0]="/kernel/drivers/platform/x86"|' \
    dkms.conf
echo "%{version}" > VERSION
%endif

%build
for kernel_version in %{?kernel_versions}; do
    make %{?_smp_mflags} -C "${kernel_version##*___}" \
        M="$PWD/_kmod_build_${kernel_version%%___*}" modules
done

%install
for kernel_version in %{?kernel_versions}; do
    install -D -m 0644 _kmod_build_${kernel_version%%___*}/%{modulename}.ko \
        %{buildroot}%{kmodinstdir_prefix}/${kernel_version%%___*}/%{kmodinstdir_postfix}/%{modulename}.ko
done
%{?akmod_install}

%if !0%{?kernels:1}
install -d %{buildroot}%{_usrsrc}/%{modulename}-%{version}
install -m 0644 %{modulename}.c Makefile dkms.conf VERSION \
    %{buildroot}%{_usrsrc}/%{modulename}-%{version}/

install -D -m 0644 %{SOURCE1} \
    %{buildroot}%{_metainfodir}/%{appid}.metainfo.xml
%terra_appstream
%endif

%if !0%{?kernels:1}
%files -n %{commonname}
%license LICENSE
%doc README.md
%{_metainfodir}/%{appid}.metainfo.xml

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
%endif

%changelog
* Sat Dec 12 2026 Kyle Gospodnetich <me@kylegospodneti.ch> - 0.3.5-2
- Combined akmod and dkms packages into single build

* Thu Oct 22 2026 Kyle Gospodnetich <me@kylegospodneti.ch> - 0.3.5-1
- Initial package
