%global commit 0be120d0d580363f386a9e51ebf0370d6367f45c
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global commitdate 20261006
%global ver 0.2.1

%define buildforkernels akmod
%global debug_package %{nil}
%global modulename ayaneo-leds

%global commonname ayaneo-leds

Name:           %{modulename}-kmod
Version:        %{ver}^%{commitdate}git.%{shortcommit}
Release:        3%{?dist}
Summary:        LED RGB control for Ayaneo legacy devices
License:        GPL-2.0-or-later
URL:            https://github.com/TiPSilva/%{modulename}
Source0:        %{url}/archive/%{commit}.tar.gz#/%{modulename}-%{shortcommit}.tar.gz
BuildRequires:  kmodtool
Requires:       akmods
Requires:       %{modulename} = %{?epoch:%{epoch}:}%{version}
Packager:       Tiago Silva <tiago.paulo@live.com>

%if !0%{?kernels:1}
BuildRequires:  systemd-rpm-macros
%endif

%{expand:%(kmodtool --target %{_target_cpu} --repo terrapkg.com --kmodname %{name} %{?buildforkernels:--%{buildforkernels}} %{?kernels:--for-kernels "%{?kernels}"} 2>/dev/null) }

%description
Linux kernel module to control the RGB rings on legacy AYANEO
devices with the old EC interface.
AYANEO 2S confirmed.
With the same interface waiting confirmation:
AYANEO 2, GEEK, GEEK 1S, AIR, AIR Pro, AIR 1S,
AIR 1S Limited, AIR Plus (Mendocino), SuiPlay0X1.

# Akmods rebuilds with kernels defined; do not rebuild or reinstall userspace packages.
%if !0%{?kernels:1}
%package -n %{commonname}
Summary:        LED RGB control for Ayaneo legacy devices
License:        GPL-2.0-or-later
Requires:       %{commonname}-kmod = %{?epoch:%{epoch}:}%{version}
Provides:       %{commonname}-kmod-common = %{?epoch:%{epoch}:}%{version}
BuildArch:      noarch
Conflicts:      ayaneo-platform
Conflicts:      dkms-ayaneo-platform

%description -n %{commonname}
Linux kernel module to control the RGB rings on legacy AYANEO
devices with the old EC interface.
AYANEO 2S confirmed.
with the same interface waiting confirmation:
AYANEO 2, GEEK, GEEK 1S, AIR, AIR Pro, AIR 1S,
AIR 1S Limited, AIR Plus (Mendocino), SuiPlay0X1.
This package contains common files for the akmod.
%endif

%prep
%{?kmodtool_check}
kmodtool  --target %{_target_cpu}  --repo terrapkg.com --kmodname %{name} %{?buildforkernels:--%{buildforkernels}} %{?kernels:--for-kernels "%{?kernels}"} 2>/dev/null

%autosetup -p1 -n %{modulename}-%{commit}

for kernel_version in %{?kernel_versions}; do
    mkdir _kmod_build_${kernel_version%%___*}
    cp -fr ayaneo-leds.c Makefile _kmod_build_${kernel_version%%___*}/
done

%build
for kernel_version in %{?kernel_versions}; do
    pushd _kmod_build_${kernel_version%%___*}/
        %make_build KDIR="${kernel_version##*___}"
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
%files -n %{commonname}
%license LICENSE
%doc README.md TESTING.md
%endif

%changelog
* Sat Dec 12 2026 Kyle Gospodnetich <me@kylegospodneti.ch> - 0.2.1^20261006git.0be120d-3
- Combined akmod and dkms packages into single build

* Wed Sep 30 2026 Tiago Silva <tiago.paulo@live.com> - 0.2.1^20260930git.11e5e4c-1
- Initial package
