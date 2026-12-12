%global commit 853c3b8020b2c9e59115538022a5151803d2dfcc
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global commitdate 20261208
%global ver 0.10.5
%define buildforkernels akmod
%global debug_package %{nil}
%global modulename xpadneo

%global appid io.github.atar_axis.xpadneo
%global commonname xpadneo-nightly
%global dkmsname dkms-%{modulename}-nightly

Name:           %{modulename}-nightly-kmod
Version:        %{ver}^%{commitdate}git%{shortcommit}
Release:        2%{?dist}
Summary:        Advanced Linux Driver for Xbox One Wireless Gamepad
License:        GPL-2.0-only AND GPL-3.0-or-later
URL:            https://atar-axis.github.io/xpadneo
Source0:        https://github.com/atar-axis/xpadneo/archive/%{commit}.tar.gz#/xpadneo-%{shortcommit}.tar.gz
BuildRequires:  kmodtool
BuildRequires:  systemd-rpm-macros
Requires:       akmods
Requires:       bluez
Requires:       bluez-tools
Requires:       %{modulename}-nightly-kmod-common = %{?epoch:%{epoch}:}%{version}
Requires:       %{modulename}-nightly-akmod-modules = %{?epoch:%{epoch}:}%{version}
Conflicts:      dkms-%{modulename}
Packager:       Gilver E. <roachy@fyralabs.com>

Source1:        dkms-%{modulename}.conf
Source2:        no-weak-modules.conf
%if !0%{?kernels:1}
BuildRequires:  make
BuildRequires:  sed
%endif

%{expand:%(kmodtool --target %{_target_cpu} --repo terrapkg.com --kmodname %{name} %{?buildforkernels:--%{buildforkernels}} %{?kernels:--for-kernels "%{?kernels}"} 2>/dev/null) }

%description
Advanced Linux Driver for Xbox One Wireless Gamepad.

# Akmods rebuilds with kernels defined; do not rebuild or reinstall userspace packages.
%if !0%{?kernels:1}
%package -n %{commonname}
Summary:        Advanced Linux Driver for Xbox One Wireless Gamepad common files
License:        GPL-2.0-only AND GPL-3.0-or-later
Requires:       %{commonname}-kmod = %{?epoch:%{epoch}:}%{version}
Provides:       %{commonname}-kmod-common = %{?epoch:%{epoch}:}%{version}
Obsoletes:      %{commonname}-kmod-common < %{?epoch:%{epoch}:}0.9.7^20241224git.8d20a23-5%{?dist}
BuildArch:      noarch
Requires:       (%{commonname}-akmod-modules = %{?epoch:%{epoch}:}%{version}-%{release} if akmod-%{modulename}-nightly)

%description -n %{commonname}
Advanced Linux Driver for Xbox One Wireless Gamepad common files.

%package -n %{commonname}-akmod-modules
Summary:       Modules for Akmods
Requires:      %{commonname}-kmod = %{?epoch:%{epoch}:}%{version}
BuildArch:     noarch

%description -n %{commonname}-akmod-modules
Akmods modules for the akmod-%{commonname} package.

%package -n %{dkmsname}
Summary:        Advanced Linux Driver for Xbox One Wireless Gamepad
License:        GPL-2.0-only AND GPL-3.0-or-later
Requires:       bluez
Requires:       bluez-tools
Requires:       %{modulename}-nightly-kmod-common = %{?epoch:%{epoch}:}%{version}
Requires:       dkms
Conflicts:      akmod-%{modulename}-nightly
BuildArch:      noarch
Provides:       %{modulename}-nightly-kmod = %{?epoch:%{epoch}:}%{version}-%{release}

%description -n %{dkmsname}
Advanced Linux Driver for Xbox One Wireless Gamepad.
%endif

%prep
%{?kmodtool_check}
kmodtool  --target %{_target_cpu}  --repo terrapkg.com --kmodname %{name} %{?buildforkernels:--%{buildforkernels}} %{?kernels:--for-kernels "%{?kernels}"} 2>/dev/null

%autosetup -p1 -n %{modulename}-%{commit}

for kernel_version in %{?kernel_versions}; do
    mkdir _kmod_build_${kernel_version%%___*}
    cp -fr hid-xpadneo/src/* _kmod_build_${kernel_version%%___*}
done

%if !0%{?kernels:1}
/usr/bin/sed -nE '/^BUILT_MODULE_NAME/{s@^.+"(.+)"@\1@; s|-|_|g; p}' hid-xpadneo/dkms.conf.in > xpadneo.conf

cp -f %{SOURCE1} hid-xpadneo/src/dkms.conf

sed -i -e 's/__VERSION_STRING/%{version}/g' hid-xpadneo/src/dkms.conf
sed -i -e 's/$(VERSION)/v%{version}/g' hid-xpadneo/src/Makefile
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
# Create empty tree:
mkdir -p %{buildroot}%{_usrsrc}/%{modulename}-%{version}/
cp -fr hid-xpadneo/src/* %{buildroot}%{_usrsrc}/%{modulename}-%{version}/

%if %{defined fedora}
# Do not enable weak modules support in Fedora (no kABI):
install -Dpm644 %{SOURCE2} %{buildroot}%{_sysconfdir}/dkms/%{modulename}.conf
%endif

%{__make} install-all PREFIX="%{buildroot}" ETC_PREFIX="%{_prefix}/lib" VERSION="%{version}"

# Akmods modules
install -Dm644 xpadneo.conf -t %{buildroot}%{_modulesloaddir}
%endif

%if !0%{?kernels:1}
%files -n %{commonname}
%license LICENSE.md
# Let RPM handle the docs
%doc %{_docdir}/xpadneo/*
%{_modprobedir}/xpadneo.conf
%{_udevrulesdir}/60-xpadneo.rules
%{_udevrulesdir}/70-xpadneo-disable-hidraw.rules
%{_metainfodir}/%{appid}.metainfo.xml

%files -n %{commonname}-akmod-modules
%{_modulesloaddir}/xpadneo.conf

%post -n %{dkmsname}
dkms add -m %{modulename} -v %{version} -q --rpm_safe_upgrade || :
# Rebuild and make available for the currently running kernel:
dkms build -m %{modulename} -v %{version} -q || :
dkms install -m %{modulename} -v %{version} -q --force || :

%preun -n %{dkmsname}
# Remove all versions from DKMS registry:
dkms remove -m %{modulename} -v %{version} -q --all --rpm_safe_upgrade || :

%files -n %{dkmsname}
%{_usrsrc}/%{modulename}-%{version}
%if %{defined fedora}
%{_sysconfdir}/dkms/%{modulename}.conf
%endif
%endif

%changelog
* Sat Dec 12 2026 Kyle Gospodnetich <me@kylegospodneti.ch> - 0.10.5^20261208git853c3b8-2
- Combined akmod and dkms packages into single build

* Sat Apr 11 2026 Gilver E. <roachy@fyralabs.com> - 0.10.2^45f3982git20260411
- Separated nightly builds into their own packages
* Fri Mar 07 2025 Gilver E. <rockgrub@disroot.org>
- Package refactoring
