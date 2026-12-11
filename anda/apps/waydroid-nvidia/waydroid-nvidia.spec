%global waydroid_commit a33a5c0b31d89d6ce687381104b30aff4dd2d330
%global waydroid_version 1.6.3
%global selinuxtype targeted
%global debug_package %{nil}

# Keep RPM from inferring Provides/Requires out of the prepackaged Waydroid
# binaries; the fallbacks cover build roots that do not define the
# appstream/icon macros used by %files.
%{!?_appsdir:%global _appsdir %{_datadir}/applications}
%{!?_metainfodir:%global _metainfodir %{_datadir}/metainfo}
%{!?_hicolordir:%global _hicolordir %{_datadir}/icons/hicolor}
%global __requires_exclude_from ^%{_prefix}/lib/waydroid-nvidia/.*$
%global __provides_exclude_from ^%{_prefix}/lib/waydroid-nvidia/.*$

# The native bundle is verified against its own BUILD-RECORD.json (sha256 per
# file) by install-native.sh during %install and again by the setup at runtime.
# RPM's brp-strip runs after %install and shrinks 51 of those ELFs (measured:
# 3052104 -> 599512 bytes, 36 -> 30 sections), which breaks the record, so keep
# the payload byte-identical and skip the strip steps for this package.
# add-determinism's zip handler repacks the vendor image (measured: 207124537 ->
# 207124517 bytes, different CRCs), which breaks the sha256 its channel names.
# The handler only runs when SOURCE_DATE_EPOCH is set, which rpmbuild always is.
%global add_determinism_options --handler=-zip

%global __brp_strip %{nil}
%global __brp_strip_comment_note %{nil}
%global __brp_strip_static_archive %{nil}

Name:           waydroid-nvidia
Version:        0.4.0
%global tag v%{version}

Release:        1%{?dist}
Summary:        Waydroid with NVIDIA GPU acceleration
License:        MIT AND GPL-3.0-or-later AND Apache-2.0 AND BSD-3-Clause
URL:            https://github.com/Shiro836/waydroid-nvidia
Packager:       Kyle Gospodnetich <me@kylegospodneti.ch>
Source0:        %{url}/archive/refs/tags/%{tag}.tar.gz
Source1:        https://github.com/waydroid/waydroid/archive/%{waydroid_commit}.tar.gz
Source2:        %{url}/releases/download/%{tag}/waydroid-nvidia-host-x86_64-%{tag}.tar.zst
Source3:        %{url}/releases/download/%{tag}/waydroid-nvidia-guest-android-x86_64-%{tag}.tar.zst
Source4:        %{url}/releases/download/%{tag}/waydroid-nvidia-guest-prebuilts-%{tag}.tar.zst
Source5:        waydroid-nvidia.te
Source6:        dev-binderfs.mount
Source7:        waydroid-nvidia.fc
Source8:        %{url}/releases/download/%{tag}/waydroid-nvidia-native-x86_64-%{tag}.tar.zst
Source9:        %{url}/releases/download/%{tag}/waydroid-nvidia-vendor-x86_64-%{tag}.zip
Source10:       %{url}/releases/download/%{tag}/waydroid-nvidia-vendor-ota-%{tag}.json

Patch0:         %{url}/raw/%{tag}/patches/waydroid/0001-nvidia-integration.patch
Patch1:         %{url}/raw/%{tag}/waydroid/0001-lxc-nvidia-native-mounts.patch


ExclusiveArch:  x86_64

BuildRequires:  make
BuildRequires:  tar
BuildRequires:  zstd
BuildRequires:  selinux-policy-devel
BuildRequires:  container-selinux
BuildRequires:  systemd
BuildRequires:  python3-devel
BuildRequires:  systemd-rpm-macros
BuildRequires:  desktop-file-utils
BuildRequires:  libappstream-glib

Requires:       python3dist(gbinder-python) >= 1.3
Requires:       python3dist(dbus-python)
Requires:       python3-gobject
Requires:       lxc
Requires:       gtk3
Requires:       (%{name}-selinux = %{version}-%{release} if selinux-policy-%{selinuxtype})
Requires:       nftables
Requires:       iproute
Requires:       dnsmasq
Requires:       binutils
Requires:       e2fsprogs
Requires:       util-linux
Requires:       libepoxy
Requires:       libdrm
Requires:       mesa-libgbm
Requires:       libX11
Requires:       expat
Requires:       vulkan-loader
Provides:       waydroid = %{waydroid_version}
Conflicts:      waydroid

%description
Waydroid with NVIDIA GPU acceleration, replacing the stock Waydroid package. It ships three driver
modes: nvidia-prolapse (the default), glibc-shim (NVIDIA's own driver runs inside Android) and
venus (the vendor image renders through a host-side server, which needs the open kernel modules).
Requires nvidia-drm.modeset=1. Re-run waydroid-nvidia-setup after a driver or package update.

%package selinux
Summary:        SELinux policy module for Waydroid
Requires:       %{name} = %{version}-%{release}
Requires:       container-selinux
%{?selinux_requires}

%description selinux
This package contains the SELinux policy module necessary to run Waydroid.

%prep
%setup -q -n waydroid-nvidia-%{version} -a 1

pushd waydroid-%{waydroid_commit}
%autopatch -m0 -M1 -p1
# The helper installed by the patch must be byte-identical to the one shipped in the release tarball.
cmp ../waydroid/nvidia_native.py tools/helpers/nvidia_native.py
# The rootfs SELinux context comes from rootfs_context() (0001-nvidia-integration); do not pin
# context= here, or every mount carries it twice and the "no context" fallback is lost.
popd

mkdir host guest SELinux
tar --zstd -xf %{SOURCE2} -C host
tar --zstd -xf %{SOURCE3} -C guest
tar --zstd -xf %{SOURCE4} -C guest
cp %{SOURCE5} %{SOURCE7} SELinux/
cp waydroid-%{waydroid_commit}/LICENSE LICENSE.waydroid

%build
%{__make} -C SELinux NAME=%{selinuxtype} -f /usr/share/selinux/devel/Makefile

%install
# The bundled Android (bionic) libraries carry RUNPATH entries pointing at the upstream CI build
# directories. Only the "invalid runpath" check (0x0002) is relaxed; the other brp checks stay on,
# the files are loaded by the guest's linker (not the host's), and stripping them would break the
# vendor image gate, which requires the bundle binaries to remain byte-identical.
export QA_RPATHS=$(( 0x0002 | ${QA_RPATHS:-0} ))
%{__make} -C waydroid-%{waydroid_commit} install \
    DESTDIR=%{buildroot} USE_SYSTEMD=1 USE_DBUS_ACTIVATION=1 USE_NFTABLES=1
%py_byte_compile %{python3} %{buildroot}%{_prefix}/lib/waydroid

%{__install} -d %{buildroot}%{_unitdir}
%{__install} -d %{buildroot}%{_datadir}/selinux/%{selinuxtype}
%{__install} -p -m 0644 %{SOURCE6} %{buildroot}%{_unitdir}/
%{__install} -p -m 0644 SELinux/waydroid-nvidia.pp \
    %{buildroot}%{_datadir}/selinux/%{selinuxtype}/waydroid-nvidia.pp
sed -i '/^\[Unit\]/a Wants=dev-binderfs.mount' %{buildroot}%{_unitdir}/waydroid-container.service
sed -i '/^\[Service\]/a ExecStartPre=/usr/bin/ln -sf /dev/binderfs/binder /dev/binderfs/vndbinder /dev/binderfs/hwbinder /dev/' %{buildroot}%{_unitdir}/waydroid-container.service

%{__install} -d %{buildroot}%{_prefix}/lib/waydroid-nvidia/guest
%{__install} -p -m 0755 host/virgl_test_server host/virgl_render_server \
    %{buildroot}%{_prefix}/lib/waydroid-nvidia/
%{__install} -p -m 0755 host/libvirglrenderer.so.1 \
    %{buildroot}%{_prefix}/lib/waydroid-nvidia/

for rel in \
    vendor/lib/hw/vulkan.virtio.so \
    vendor/lib/egl/libEGL_angle.so \
    vendor/lib/egl/libGLESv1_CM_angle.so \
    vendor/lib/egl/libGLESv2_angle.so \
    vendor/lib64/hw/vulkan.virtio.so \
    vendor/lib64/egl/libEGL_angle.so \
    vendor/lib64/egl/libGLESv1_CM_angle.so \
    vendor/lib64/egl/libGLESv2_angle.so \
    vendor/lib64/libgbm_mesa_wrapper.so \
    vendor/lib64/hw/hwcomposer.waydroid.so; do
    test -f "guest/$rel"
    %{__install} -D -p -m 0644 "guest/$rel" \
        "%{buildroot}%{_prefix}/lib/waydroid-nvidia/guest/$rel"
done
%{__install} -D -p -m 0755 guest/system/bin/surfaceflinger \
    %{buildroot}%{_prefix}/lib/waydroid-nvidia/guest/system/bin/surfaceflinger

# nvidia-prolapse (the 0.2.0 default mode): native bundle + vendor image + OTA channel
%{__install} -d %{buildroot}%{_prefix}/lib/waydroid-nvidia
packaging/native/install-native.sh "$PWD" %{SOURCE8} %{SOURCE9} %{SOURCE10} %{buildroot} %{tag}

%global integration_dir packaging/aur/waydroid-nvidia-bin
%{__install} -D -p -m 0644 %{integration_dir}/wd-venus.service \
    %{buildroot}%{_userunitdir}/wd-venus.service
%{__install} -D -p -m 0644 %{integration_dir}/waydroid-venus.tmpfiles \
    %{buildroot}%{_tmpfilesdir}/waydroid-venus.conf
%{__install} -D -p -m 0644 %{integration_dir}/waydroid-nvidia.rules \
    %{buildroot}%{_udevrulesdir}/70-waydroid-nvidia.rules
%{__install} -D -p -m 0644 %{integration_dir}/waydroid-nvidia-gpu.rules \
    %{buildroot}%{_udevrulesdir}/70-waydroid-nvidia-gpu.rules
%{__install} -D -p -m 0755 %{integration_dir}/waydroid-nvidia-setup \
    %{buildroot}%{_bindir}/waydroid-nvidia-setup

%check
test -x %{buildroot}%{_prefix}/lib/waydroid-nvidia/virgl_test_server
test -f %{buildroot}%{_prefix}/lib/waydroid-nvidia/guest/vendor/lib/hw/vulkan.virtio.so
test -f %{buildroot}%{_prefix}/lib/waydroid-nvidia/guest/vendor/lib64/hw/vulkan.virtio.so
# The nvidia-prolapse and glibc-shim modes only work if install-native.sh ran:
# without the bundle and the driver-mode helper the setup aborts on its first run.
test -f %{buildroot}%{_prefix}/lib/waydroid-nvidia/native/release/BUILD-RECORD.json
test -x %{buildroot}%{_prefix}/lib/waydroid-nvidia/native/dev/driver-mode
test -x %{buildroot}%{_prefix}/lib/waydroid-nvidia/wd-native
test -f %{buildroot}%{_prefix}/lib/waydroid-nvidia/vendor/waydroid-nvidia-vendor-x86_64-%{tag}.zip
test -f %{buildroot}%{_prefix}/lib/waydroid-nvidia/vendor/waydroid-nvidia-vendor-ota-%{tag}.json

%pre selinux
%selinux_relabel_pre -s %{selinuxtype}

%post selinux
%selinux_modules_install -s %{selinuxtype} %{_datadir}/selinux/%{selinuxtype}/waydroid-nvidia.pp
%selinux_relabel_post -s %{selinuxtype}
if [ "$1" -le "1" ]; then
    %systemd_postun_with_restart waydroid-container.service
fi

%postun selinux
if [ "$1" -eq 0 ]; then
    %selinux_modules_uninstall -s %{selinuxtype} waydroid-nvidia
    %selinux_relabel_post -s %{selinuxtype}
fi

%post
# /var/lib/waydroid-nvidia is created at runtime by the setup: apply the new fcontext
restorecon -R /var/lib/waydroid-nvidia > /dev/null 2>&1 || :
waydroid upgrade -o > /dev/null || :
%systemd_post waydroid-container.service
%systemd_user_post wd-venus.service
%tmpfiles_create waydroid-venus.conf
udevadm control --reload > /dev/null 2>&1 || :
udevadm trigger --subsystem-match=drm > /dev/null 2>&1 || :

%preun
%systemd_preun waydroid-container.service
%systemd_user_preun wd-venus.service

%postun
%systemd_postun_with_restart waydroid-container.service
%systemd_user_postun_with_restart wd-venus.service

%files
%license LICENSE LICENSE.waydroid
%doc README.md docs/
%{_prefix}/lib/waydroid
%{_prefix}/lib/waydroid-nvidia
%{_appsdir}/Waydroid.desktop
%{_appsdir}/waydroid.market.desktop
%{_appsdir}/waydroid.app.install.desktop
%{_metainfodir}/id.waydro.waydroid.metainfo.xml
%{_hicolordir}/512x512/apps/waydroid.png
%{_bindir}/waydroid
%{_bindir}/waydroid-nvidia-setup
%{_unitdir}/waydroid-container.service
%{_userunitdir}/wd-venus.service
%{_unitdir}/dev-binderfs.mount
%{_tmpfilesdir}/waydroid-venus.conf
%{_udevrulesdir}/70-waydroid-nvidia.rules
%{_udevrulesdir}/70-waydroid-nvidia-gpu.rules
%{_datadir}/dbus-1/system-services/id.waydro.Container.service
%{_datadir}/dbus-1/system.d/id.waydro.Container.conf
%{_datadir}/polkit-1/actions/id.waydro.Container.policy
%{_datadir}/desktop-directories/waydroid.directory
%{_sysconfdir}/xdg/menus/applications-merged/waydroid.menu

%files selinux
%doc SELinux/waydroid-nvidia.te
%{_datadir}/selinux/%{selinuxtype}/waydroid-nvidia.pp

%changelog
* Mon Dec 07 2026 nklowns <nklowns@users.noreply.github.com> - 0.4.0-1
- Bump to v0.4.0: nvidia-prolapse is the default mode, with glibc-shim and venus selectable
- Drop 0001-source-native-execstartpre.patch (fixed upstream in Shiro836/waydroid-nvidia#46)
- Require e2fsprogs (debugfs) and util-linux (unshare) for the driver gates
- Assert the native bundle, wd-native and the vendor image in %check
- Install the release's own 70-waydroid-nvidia-gpu.rules instead of a local copy
- Drop the inline AppArmor edits: 0.4.0's drop_unsupported_apparmor() keeps the key only when the host LXC parses it
- Restore the upstream OTA channel defaults: setup runs `waydroid init` without -c/-v, and so does its own advice
- List the bundled permissive licenses (Apache-2.0, BSD-3-Clause) in License
* Mon Nov 09 2026 nklowns <nklowns@users.noreply.github.com> - 0.2.0-1
- Package the nvidia-prolapse default mode: native bundle, vendor image, OTA channel
- Apply waydroid/0001-lxc-nvidia-native-mounts.patch and install the nvidia_native helper
- Ship 70-waydroid-nvidia-gpu.rules (systemd alias for the NVIDIA render node)
- Label /var/lib/waydroid-nvidia with waydroid_data_t and restorecon it in %post
- Drop setup-firewalld/mount-secontext/no-apparmor: superseded by 0001-nvidia-integration
- Fix Requires using the unexpanded %{evr} macro
* Sun Sep 13 2026 Kyle Gospodnetich <me@kylegospodneti.ch> - 0.1.2-1
- Package waydroid-nvidia with its pinned Waydroid base and NVIDIA payloads
- Preserve the Fedora patches and Waydroid SELinux policy
