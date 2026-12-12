%global commit 22b21121e66f34140002a9d8651dbe0a684d3ac3
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global commitdate 20261209
%global ver 0.3.0
%define buildforkernels akmod
%global debug_package %{nil}
%global modulename hid-fanatecff

%global commonname hid-fanatecff
%global dkmsname dkms-%{modulename}

Name:           %{modulename}-kmod
Version:        %{ver}^%{commitdate}git.%{shortcommit}
Release:        2%{?dist}
Summary:        Fanatec force feedback kernel module
License:        GPL-2.0-only
URL:            https://github.com/gotzl/%{modulename}
Source0:        %{url}/archive/%{commit}.tar.gz#/%{modulename}-%{shortcommit}.tar.gz
BuildRequires:  kmodtool
Requires:       akmods
Requires:       %{modulename} = %{?epoch:%{epoch}:}%{version}
Requires:       %{modulename}-akmod-modules = %{?epoch:%{epoch}:}%{version}
Conflicts:      dkms-%{modulename}

Source1:        %{dkmsname}.conf
Source2:        no-weak-modules.conf
%if !0%{?kernels:1}
BuildRequires:  systemd-rpm-macros
%endif

%{expand:%(kmodtool --target %{_target_cpu} --repo terrapkg.com --kmodname %{name} %{?buildforkernels:--%{buildforkernels}} %{?kernels:--for-kernels "%{?kernels}"} 2>/dev/null) }

%description
Driver to support Fanatec input devices, in particular force feedback of
various wheel-bases.

# Akmods rebuilds with kernels defined; do not rebuild or reinstall userspace packages.
%if !0%{?kernels:1}
%package -n %{commonname}
Summary:        Fanatec force feedback driver common files
License:        GPL-2.0-only
Requires:       %{commonname}-kmod = %{?epoch:%{epoch}:}%{version}
Provides:       %{commonname}-kmod-common = %{?epoch:%{epoch}:}%{version}
BuildArch:      noarch
Requires:       (%{commonname}-akmod-modules = %{?epoch:%{epoch}:}%{version}-%{release} if akmod-%{modulename})

%description -n %{commonname}
Driver to support Fanatec input devices, in particular force feedback of
various wheel-bases. This package contains common files shared between the
akmod and dkms variants.

%package -n %{commonname}-akmod-modules
Summary:       Modules for Akmods
Requires:      %{commonname}-kmod = %{?epoch:%{epoch}:}%{version}
BuildArch:     noarch

%description -n %{commonname}-akmod-modules
Akmods modules for the akmod-%{commonname} package.

%package -n %{dkmsname}
Summary:        Fanatec force feedback kernel module (DKMS)
License:        GPL-2.0-only
Requires:       %{modulename} = %{?epoch:%{epoch}:}%{version}
Requires:       dkms
Conflicts:      akmod-%{modulename}

BuildArch:      noarch
Provides:       %{modulename}-kmod = %{?epoch:%{epoch}:}%{version}-%{release}

%description -n %{dkmsname}
Driver to support Fanatec input devices, in particular force feedback of
various wheel-bases.
%endif

%prep
%{?kmodtool_check}
kmodtool  --target %{_target_cpu}  --repo terrapkg.com --kmodname %{name} %{?buildforkernels:--%{buildforkernels}} %{?kernels:--for-kernels "%{?kernels}"} 2>/dev/null

%autosetup -p1 -n %{modulename}-%{commit}

for kernel_version in %{?kernel_versions}; do
    mkdir _kmod_build_${kernel_version%%___*}
    cp -fr Kbuild Makefile *.c *.h _kmod_build_${kernel_version%%___*}/
done

%if !0%{?kernels:1}
echo hid-fanatec > %{commonname}.conf

cp -f %{SOURCE1} dkms.conf
sed -i -e 's/__VERSION_STRING/%{version}/g' dkms.conf
%endif

%build
for kernel_version in %{?kernel_versions}; do
    pushd _kmod_build_${kernel_version%%___*}/
        %make_build -C "${kernel_version##*___}" M=$(pwd) modules
    popd
done

%install
for kernel_version in %{?kernel_versions}; do
    mkdir -p %{buildroot}/%{kmodinstdir_prefix}/${kernel_version%%___*}/%{kmodinstdir_postfix}/
    install -p -m 0755 _kmod_build_${kernel_version%%___*}/*.ko \
        %{buildroot}/%{kmodinstdir_prefix}/${kernel_version%%___*}/%{kmodinstdir_postfix}/
done
%{?akmod_install}

%if !0%{?kernels:1}
mkdir -p %{buildroot}%{_usrsrc}/%{modulename}-%{version}/
cp -fr Kbuild Makefile *.c *.h dkms.conf %{buildroot}%{_usrsrc}/%{modulename}-%{version}/

%if 0%{?fedora}
install -Dpm644 %{SOURCE2} %{buildroot}%{_sysconfdir}/dkms/%{modulename}.conf
%endif

# UDev rules:
install -Dpm644 fanatec.rules %{buildroot}%{_udevrulesdir}/99-fanatec.rules

# Akmods modules
install -Dm644 %{commonname}.conf -t %{buildroot}%{_modulesloaddir}
%endif

%if !0%{?kernels:1}
%files -n %{commonname}
%license LICENSE
%doc README.md
%{_udevrulesdir}/99-fanatec.rules

%files -n %{commonname}-akmod-modules
%{_modulesloaddir}/%{commonname}.conf

%post -n %{dkmsname}
dkms add -m %{modulename} -v %{version} -q --rpm_safe_upgrade || :
dkms build -m %{modulename} -v %{version} -q || :
dkms install -m %{modulename} -v %{version} -q --force || :

%preun -n %{dkmsname}
dkms remove -m %{modulename} -v %{version} -q --all --rpm_safe_upgrade || :

%files -n %{dkmsname}
%{_usrsrc}/%{modulename}-%{version}
%if 0%{?fedora}
%{_sysconfdir}/dkms/%{modulename}.conf
%endif
%endif

%changelog
* Sat Dec 12 2026 Kyle Gospodnetich <me@kylegospodneti.ch> - 0.3.0^20261209git.22b2112-2
- Combined akmod and dkms packages into single build

* Thu Apr 02 2026 Kyle Gospodnetich <me@kylegospodneti.ch>
- Initial package
