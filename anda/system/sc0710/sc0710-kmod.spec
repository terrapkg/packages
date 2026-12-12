%global commit 73fbf2e7f0f1e0384c920a30a4ad75bfa392dd13
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global commitdate 20261208
%global ver 0
%define buildforkernels akmod
%global debug_package %{nil}
%global modulename sc0710

%global commonname sc0710
%global dkmsname dkms-%{modulename}

Name:           %{modulename}-kmod
Version:        %{ver}^%{commitdate}git.%{shortcommit}
Release:        2%{?dist}
Summary:        Elgato 4K60 Pro MK.2 / 4K Pro capture card driver
License:        GPL-2.0-only
URL:            https://github.com/Nakildias/sc0710
Source0:        https://github.com/Nakildias/sc0710/archive/%{commit}.tar.gz#/sc0710-%{shortcommit}.tar.gz
BuildRequires:  kmodtool
Requires:       akmods
Requires:       %{modulename} = %{?epoch:%{epoch}:}%{version}
Conflicts:      dkms-%{modulename}
Packager:       Kyle Gospodnetich <me@kylegospodneti.ch>

Source1:        %{dkmsname}.conf
Source2:        no-weak-modules.conf
%if !0%{?kernels:1}
BuildRequires:  systemd-rpm-macros
%endif

%{expand:%(kmodtool --target %{_target_cpu} --repo terrapkg.com --kmodname %{name} %{?buildforkernels:--%{buildforkernels}} %{?kernels:--for-kernels "%{?kernels}"} 2>/dev/null) }

%description
Elgato 4K60 Pro MK.2 / 4K Pro capture card driver.

# Akmods rebuilds with kernels defined; do not rebuild or reinstall userspace packages.
%if !0%{?kernels:1}
%package -n %{commonname}
Summary:        Elgato 4K60 Pro MK.2 / 4K Pro capture card driver common files
License:        GPL-2.0-only
Requires:       %{commonname}-kmod = %{?epoch:%{epoch}:}%{version}
Provides:       %{commonname}-kmod-common = %{?epoch:%{epoch}:}%{version}
BuildArch:      noarch

%description -n %{commonname}
Elgato 4K60 Pro MK.2 / 4K Pro capture card driver common files.

%package -n %{dkmsname}
Summary:        Elgato 4K60 Pro MK.2 / 4K Pro capture card driver (DKMS)
License:        GPL-2.0-only
Requires:       %{modulename} = %{?epoch:%{epoch}:}%{version}
Requires:       dkms
Conflicts:      akmod-%{modulename}

BuildArch:      noarch
Provides:       %{modulename}-kmod = %{?epoch:%{epoch}:}%{version}-%{release}

%description -n %{dkmsname}
Elgato 4K60 Pro MK.2 / 4K Pro capture card driver (DKMS).
%endif

%prep
%{?kmodtool_check}
kmodtool  --target %{_target_cpu}  --repo terrapkg.com --kmodname %{name} %{?buildforkernels:--%{buildforkernels}} %{?kernels:--for-kernels "%{?kernels}"} 2>/dev/null

%autosetup -p1 -n %{modulename}-%{commit}

for kernel_version in %{?kernel_versions}; do
    mkdir _kmod_build_${kernel_version%%___*}
    cp -fr lib Makefile _kmod_build_${kernel_version%%___*}
done

%if !0%{?kernels:1}
cp -f %{SOURCE1} dkms.conf

sed -i -e 's/__VERSION_STRING/%{version}/g' dkms.conf
%endif

%build
for kernel_version in %{?kernel_versions}; do
    pushd _kmod_build_${kernel_version%%___*}/
        %make_build -C "${kernel_version##*___}" M=$(pwd) VERSION="v%{version}" modules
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
cp -fr lib Makefile dkms.conf %{buildroot}%{_usrsrc}/%{modulename}-%{version}/

%if 0%{?fedora}
install -Dpm644 %{SOURCE2} %{buildroot}%{_sysconfdir}/dkms/%{modulename}.conf
%endif
%endif

%if !0%{?kernels:1}
%files -n %{commonname}
%license LICENSE
%doc README.md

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
* Sat Dec 12 2026 Kyle Gospodnetich <me@kylegospodneti.ch> - 0^20261208git.73fbf2e-2
- Combined akmod and dkms packages into single build

* Fri Apr 03 2026 Kyle Gospodnetich <me@kylegospodneti.ch>
- Initial package
