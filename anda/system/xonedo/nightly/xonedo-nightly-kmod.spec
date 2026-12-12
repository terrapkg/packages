%global commit 36a2a87d9d3604a8ee61f50d846cdb72d96c9f7a
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global commitdate 20261208
%global relver 0.5.8-ogc1
%global ver %(echo %{relver} | sed 's/-/~/g')
%define buildforkernels akmod
%global debug_package %{nil}
%global modulename xonedo

%global _dracutconfdir %{_prefix}/lib/dracut/dracut.conf.d
%global firmware_hash0 080ce4091e53a4ef3e5fe29939f51fd91f46d6a88be6d67eb6e99a5723b3a223
%global firmware_hash1 48084d9fa53b9bb04358f3bb127b7495dc8f7bb0b3ca1437bd24ef2b6eabdf66
%global firmware_hash2 0023a7bae02974834500c665a281e25b1ba52c9226c84989f9084fa5ce591d9b
%global firmware_hash3 e2710daf81e7b36d35985348f68a81d18bc537a2b0c508ffdfde6ac3eae1bad7
%global commonname xonedo-nightly
%global dkmsname dkms-%{modulename}-nightly

Name:           %{modulename}-nightly-kmod
Version:        %{ver}^%{commitdate}git.%{shortcommit}
Release:        2%{?dist}
%if 0%{?fedora} <= 46 || 0%{?rhel} <= 10
Epoch:          2
%endif
Summary:        Linux kernel driver for Xbox One and Xbox Series X|S accessories
License:        GPL-2.0-or-later
URL:            https://github.com/OpenGamingCollective/xonedo
Source0:        %{url}/archive/%{commit}.tar.gz#/%{modulename}-%{shortcommit}.tar.gz
BuildRequires:  kmodtool
BuildRequires:  systemd-rpm-macros
Requires:       %{modulename}-nightly = %{?epoch:%{epoch}:}%{version}
Requires:       %{modulename}-nightly-akmod-modules = %{?epoch:%{epoch}:}%{version}
Requires:       akmods
Conflicts:      dkms-%{modulename}-nightly
Conflicts:      %{modulename}-kmod
Conflicts:      dkms-xone-nightly
Conflicts:      xone-kmod
Provides:       %{modulename}-nightly-kmod
%if 0%{?fedora} <= 43 || 0%{?rhel} <= 10
Obsoletes:      %{name} < %{?epoch:%{epoch}:}3.0^20250419git.c682b0c
%endif
Packager:       Kyle Gospodnetich <me@kylegospodneti.ch>

Source1:        modules.conf
Source2:        https://catalog.s.download.windowsupdate.com/d/msdownload/update/driver/drvs/2017/03/2ea9591b-f751-442c-80ce-8f4692cdc67b_6b555a3a288153cf04aec6e03cba360afe2fce34.cab
Source3:        https://catalog.s.download.windowsupdate.com/c/msdownload/update/driver/drvs/2017/07/1cd6a87c-623f-4407-a52d-c31be49e925c_e19f60808bdcbfbd3c3df6be3e71ffc52e43261e.cab
Source4:        https://catalog.s.download.windowsupdate.com/c/msdownload/update/driver/drvs/2017/06/1dbd7cb4-53bc-4857-a5b0-5955c8acaf71_9081931e7d664429a93ffda0db41b7545b7ac257.cab
Source5:        https://catalog.s.download.windowsupdate.com/d/msdownload/update/driver/drvs/2017/08/aeff215c-3bc4-4d36-a3ea-e14bfa8fa9d2_e58550c4f74a27e51e5cb6868b10ff633fa77164.cab
Source6:        https://www.microsoft.com/en-us/legal/terms-of-use
Source7:        no-weak-modules.conf
%if !0%{?kernels:1}
BuildRequires:  cabextract
BuildRequires:  sed
%endif

%{expand:%(kmodtool --target %{_target_cpu} --repo terrapkg.com --kmodname %{name} %{?buildforkernels:--%{buildforkernels}} %{?kernels:--for-kernels "%{?kernels}"} 2>/dev/null) }

%description
Linux kernel driver for Xbox One and Xbox Series X|S accessories. Compatible with the xpad kernel module.

# Akmods rebuilds with kernels defined; do not rebuild or reinstall userspace packages.
%if !0%{?kernels:1}
%package -n %{commonname}
Summary:        Linux kernel driver for Xbox One and Xbox Series X|S accessories common files
License:        GPL-2.0-or-later
Requires:       wireless-regdb
Requires:       %{commonname}-firmware = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       %{commonname}-kmod = %{?epoch:%{epoch}:}%{version}
Requires(post): dracut
Provides:       %{commonname}-kmod-common = %{?epoch:%{epoch}:}%{version}
Conflicts:      xone
Conflicts:      %{modulename}
Conflicts:      xow <= 0.5
Obsoletes:      xow <= 0.5
BuildArch:      noarch
Requires:       (%{commonname}-akmod-modules = %{?epoch:%{epoch}:}%{version}-%{release} if akmod-%{modulename}-nightly)

%description -n %{commonname}
Linux kernel driver for Xbox One and Xbox Series X|S accessories common files. Compatible with the xpad kernel module.

%package -n %{commonname}-akmod-modules
Summary:        Modules for Akmods
Requires:       %{commonname}-kmod = %{?epoch:%{epoch}:}%{version}
BuildArch:      noarch

%description -n %{commonname}-akmod-modules
Akmods modules for the akmod-%{commonname} package.

%package -n %{commonname}-firmware
Summary:         Firmware for the XBox One controller dongle
License:         Proprietary
Requires:        wireless-regdb
Conflicts:       xone-firmware
BuildArch:       noarch

%description -n %{commonname}-firmware
Proprietary firmware for XBox controller dongles.

%package -n %{dkmsname}
Summary:        Linux kernel driver for Xbox One and Xbox Series X|S accessories
License:        GPL-2.0-or-later
Requires:       %{modulename}-nightly = %{?epoch:%{epoch}:}%{version}
Requires:       dkms
Conflicts:      akmod-%{modulename}-nightly
Conflicts:      %{modulename}-kmod
Conflicts:      dkms-xone-nightly
Conflicts:      dkms-xone

%if 0%{?fedora} <= 43 || 0%{?rhel} <= 10
Obsoletes:      dkms-%{modulename} < %{?epoch:%{epoch}:}3.0^20250419git.c682b0c
%endif
BuildArch:      noarch
Provides:       %{modulename}-nightly-kmod = %{?epoch:%{epoch}:}%{version}-%{release}

%description -n %{dkmsname}
Linux kernel driver for Xbox One and Xbox Series X|S accessories. Compatible with the xpad kernel module.
%endif

%prep
%{?kmodtool_check}
kmodtool  --target %{_target_cpu}  --repo terrapkg.com --kmodname %{name} %{?buildforkernels:--%{buildforkernels}} %{?kernels:--for-kernels "%{?kernels}"} 2>/dev/null

%autosetup -p1 -n %{modulename}-%{commit}

find . -type f -name '*.c' -exec sed -i "s/#VERSION#/%{version}/" {} \;

for kernel_version in %{?kernel_versions}; do
    mkdir _kmod_build_${kernel_version%%___*}
    cp -fr auth bus driver transport Kbuild _kmod_build_${kernel_version%%___*}
done

%if !0%{?kernels:1}
/usr/bin/sed -nE '/^BUILT_MODULE_NAME/{s@^.+"(.+)"@\1@; s|-|_|g; p}' dkms.conf > %{modulename}.conf

### Firmware:
# Some of the .bin files have the same name so put them in subdirs
mkdir firm{0..4}

pushd firm0
cabextract -F FW_ACC_00U.bin %{SOURCE2}
echo %{firmware_hash0} FW_ACC_00U.bin | sha256sum -c
popd

pushd firm1
cabextract -F FW_ACC_00U.bin %{SOURCE3}
echo %{firmware_hash1} FW_ACC_00U.bin | sha256sum -c
popd

pushd firm2
cabextract -F FW_ACC_CL.bin %{SOURCE4}
echo %{firmware_hash2} FW_ACC_CL.bin | sha256sum -c
popd

pushd firm3
cabextract -F FW_ACC_BR.bin %{SOURCE5}
echo %{firmware_hash3} FW_ACC_BR.bin | sha256sum -c
popd

sed -i \
    -e 's|#VERSION#|%{version}|g' \
    -e 's|kernel/drivers/input/joystick|extra|g' \
    dkms.conf

find . -type f -name '*.c' -exec sed -i "s/#VERSION#/%{version}/" {} \;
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
cp -fr auth bus driver transport Kbuild dkms.conf %{buildroot}%{_usrsrc}/%{modulename}-%{version}/

%if 0%{?fedora}
# Do not enable weak modules support in Fedora (no kABI):
install -Dpm644 %{SOURCE7} %{buildroot}%{_sysconfdir}/dkms/%{modulename}.conf
%endif

# xone-gip-headset module should have the snd-pcm and snd-seq modules be preloaded or it will give errors on boot due to injecting late.
# It still loads afterwards, but this error is easily fixable by just loading the modules in the initramfs.
install -Dpm644 %{SOURCE1} %{buildroot}%{_dracutconfdir}/60-%{modulename}-snd.conf

# Blacklist:
install -Dpm644 install/modprobe.conf %{buildroot}%{_modprobedir}/60-%{modulename}.conf

# Firmware:
install -Dpm644 firm0/FW_ACC_00U.bin %{buildroot}%{_prefix}/lib/firmware/xone_dongle_02e6.bin
install -Dpm644 firm1/FW_ACC_00U.bin %{buildroot}%{_prefix}/lib/firmware/xone_dongle_02fe.bin
install -Dpm644 firm2/FW_ACC_CL.bin %{buildroot}%{_prefix}/lib/firmware/xone_dongle_02f9.bin
install -Dpm644 firm3/FW_ACC_BR.bin %{buildroot}%{_prefix}/lib/firmware/xone_dongle_091e.bin

# Akmods modules
install -Dm644 %{modulename}.conf -t %{buildroot}%{_modulesloaddir}

# TOU file
/usr/bin/cp %{SOURCE6} .
%endif

%if !0%{?kernels:1}
%files -n %{commonname}
%license LICENSE
%doc README.md
%{_modprobedir}/60-%{modulename}.conf
%{_dracutconfdir}/60-%{modulename}-snd.conf

%files -n %{commonname}-akmod-modules
%{_modulesloaddir}/%{modulename}.conf

%files -n %{commonname}-firmware
%license terms-of-use
%{_prefix}/lib/firmware/xone_dongle_02e6.bin
%{_prefix}/lib/firmware/xone_dongle_02fe.bin
%{_prefix}/lib/firmware/xone_dongle_02f9.bin
%{_prefix}/lib/firmware/xone_dongle_091e.bin

%postun -n %{commonname}
/usr/bin/dracut -f || :

%post -n %{commonname}-firmware
echo "The firmware for the wireless dongle is subject to Microsoft's Terms of Use:"
echo 'https://www.microsoft.com/en-us/legal/terms-of-use'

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
* Sat Dec 12 2026 Kyle Gospodnetich <me@kylegospodneti.ch> - 2:0.5.8~ogc1^20261208git.36a2a87-2
- Combined akmod and dkms packages into single build

* Sun Mar 15 2026 Kyle Gospodnetich <me@kylegospodneti.ch>
- Initial package
