%global commit de19c2c3a18e9d1d3dc4e89eae13d8413e3353d2
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global commitdate 20261128
%global ver 0.83

# Pinned to the hid-tminit submodule commit of the hid-tmff2 commit above
%global tminit_commit 8c4547288a6c182ed4ff131e36f710f11a76c4a9
%global tminit_shortcommit %(c=%{tminit_commit}; echo ${c:0:7})

%define buildforkernels akmod
%global debug_package %{nil}
%global modulename hid-tmff2

%global commonname hid-tmff2
%global dkmsname dkms-%{modulename}

Name:           %{modulename}-kmod
Version:        %{ver}^%{commitdate}git.%{shortcommit}
Release:        2%{?dist}
Summary:        Thrustmaster Force Feedback kernel module
License:        GPL-2.0-only
URL:            https://github.com/Kimplul/%{modulename}
Source0:        %{url}/archive/%{commit}.tar.gz#/%{modulename}-%{shortcommit}.tar.gz
Source1:        https://github.com/Kimplul/hid-tminit/archive/%{tminit_commit}.tar.gz#/hid-tminit-%{tminit_shortcommit}.tar.gz
BuildRequires:  kmodtool
Requires:       akmods
Requires:       %{modulename} = %{?epoch:%{epoch}:}%{version}
Requires:       %{modulename}-akmod-modules = %{?epoch:%{epoch}:}%{version}
Conflicts:      dkms-%{modulename}

Source2:        https://github.com/Kimplul/hid-tminit/archive/%{tminit_commit}.tar.gz#/hid-tminit-%{tminit_shortcommit}.tar.gz
Source3:        %{dkmsname}.conf
Source4:        no-weak-modules.conf
%if !0%{?kernels:1}
BuildRequires:  systemd-rpm-macros
%endif

%{expand:%(kmodtool --target %{_target_cpu} --repo terrapkg.com --kmodname %{name} %{?buildforkernels:--%{buildforkernels}} %{?kernels:--for-kernels "%{?kernels}"} 2>/dev/null) }

%description
Linux kernel module for Thrustmaster T300RS, T248 and (experimental) TX, T128,
T598, T-GT II and TS-XW wheels.

# Akmods rebuilds with kernels defined; do not rebuild or reinstall userspace packages.
%if !0%{?kernels:1}
%package -n %{commonname}
Summary:        Thrustmaster Force Feedback driver common files
License:        GPL-2.0-only
Requires:       %{commonname}-kmod = %{?epoch:%{epoch}:}%{version}
Provides:       %{commonname}-kmod-common = %{?epoch:%{epoch}:}%{version}
BuildArch:      noarch
Requires:       (%{commonname}-akmod-modules = %{?epoch:%{epoch}:}%{version}-%{release} if akmod-%{modulename})

%description -n %{commonname}
Linux kernel module for Thrustmaster T300RS, T248 and (experimental) TX, T128,
T598, T-GT II and TS-XW wheels. This package contains common files shared
between the akmod and dkms variants.

%package -n %{commonname}-akmod-modules
Summary:       Modules for Akmods
Requires:      %{commonname}-kmod = %{?epoch:%{epoch}:}%{version}
BuildArch:     noarch

%description -n %{commonname}-akmod-modules
Akmods modules for the akmod-%{commonname} package.

%package -n %{dkmsname}
Summary:        Thrustmaster Force Feedback kernel module (DKMS)
License:        GPL-2.0-only
Requires:       %{modulename} = %{?epoch:%{epoch}:}%{version}
Requires:       dkms
Conflicts:      akmod-%{modulename}

BuildArch:      noarch
Provides:       %{modulename}-kmod = %{?epoch:%{epoch}:}%{version}-%{release}

%description -n %{dkmsname}
Linux kernel module for Thrustmaster T300RS, T248 and (experimental) TX, T128,
T598, T-GT II and TS-XW wheels.
%endif

%prep
%{?kmodtool_check}
kmodtool  --target %{_target_cpu}  --repo terrapkg.com --kmodname %{name} %{?buildforkernels:--%{buildforkernels}} %{?kernels:--for-kernels "%{?kernels}"} 2>/dev/null

%autosetup -p1 -n %{modulename}-%{commit}

# Pull in the hid-tminit submodule sources. It builds hid-tminit-new and
# usb-tminit-new, required to switch wheels that enumerate as a generic
# "Thrustmaster FFB Wheel" (e.g. T128 Xbox version) into PC mode.
rm -rf deps/hid-tminit
mkdir -p deps/hid-tminit
tar -xf %{SOURCE1} -C deps/hid-tminit --strip-components=1

for kernel_version in %{?kernel_versions}; do
    mkdir _kmod_build_${kernel_version%%___*}
    cp -fr Kbuild Makefile src _kmod_build_${kernel_version%%___*}/
    cp -fr deps _kmod_build_${kernel_version%%___*}/
done

%if !0%{?kernels:1}
# Extract module names from Kbuild for modules-load.d
echo hid-tmff-new > %{commonname}.conf

cp -f %{SOURCE3} dkms/dkms.conf
sed -i -e 's/__VERSION_STRING/%{version}/g' dkms/dkms.conf
%endif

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
    install -p -m 0755 _kmod_build_${kernel_version%%___*}/deps/hid-tminit/*.ko \
        %{buildroot}/%{kmodinstdir_prefix}/${kernel_version%%___*}/%{kmodinstdir_postfix}/
done
%{?akmod_install}

%if !0%{?kernels:1}
# Create empty tree:
mkdir -p %{buildroot}%{_usrsrc}/%{modulename}-%{version}/
cp -fr Kbuild Makefile src deps %{buildroot}%{_usrsrc}/%{modulename}-%{version}/
install -Dpm644 dkms/dkms.conf %{buildroot}%{_usrsrc}/%{modulename}-%{version}/dkms.conf

%if 0%{?fedora}
# Do not enable weak modules support in Fedora (no kABI):
install -Dpm644 %{SOURCE4} %{buildroot}%{_sysconfdir}/dkms/%{modulename}.conf
%endif

# Akmods modules
install -Dm644 %{commonname}.conf -t %{buildroot}%{_modulesloaddir}
%endif

%if !0%{?kernels:1}
%files -n %{commonname}
%license LICENSE
%doc README.md

%files -n %{commonname}-akmod-modules
%{_modulesloaddir}/%{commonname}.conf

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
%if 0%{?fedora}
%{_sysconfdir}/dkms/%{modulename}.conf
%endif
%endif

%changelog
* Sat Dec 12 2026 Kyle Gospodnetich <me@kylegospodneti.ch> - 0.83^20261128git.de19c2c-2
- Combined akmod and dkms packages into single build

* Tue Oct 20 2026 Potajito <potajito@gmail.com> - 0.83^20260826git.d890a93-3
- Sync release bump with kmod packages now shipping hid-tminit-new and
- usb-tminit-new (https://github.com/ublue-os/bazzite/issues/3555)

* Thu Apr 02 2026 Kyle Gospodnetich <me@kylegospodneti.ch>
- Initial package
