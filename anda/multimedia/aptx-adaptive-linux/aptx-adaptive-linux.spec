%global commit cde56e94bb68b4fd213ee41889d5c6b01109121f
%global shortcommit %{sub %{commit} 1 7}
%global commit_date 20261220
%global ver 0.1.0

%global pw_commit f8d4c297321b01741f4c93a7481ceb4558efba35
%global pw_ver 1.7.0
%global wp_commit 5cf85a48704c34e539cd8b493658d38f09f0a417
%global bluez_ver 5.88
%global ldac_commit 6e0474c954103ff7aefb7908b97e65522c9208fa
%global ldac_ver 2.0.72
%global pwprefix /opt/pipewire-%{pw_ver}

%define aptx_dir %{builddir}/aptx-adaptive-linux-%{commit}
%define pw_dir %{builddir}/pipewire-%{pw_commit}
%define bluez_dir %{builddir}/bluez-%{bluez_ver}
%define ldac_dir %{builddir}/external_libldac-%{ldac_commit}

# the private pipewire modules carry a /opt RUNPATH on purpose
%global __brp_check_rpaths %{nil}
# don't let the private runtime satisfy or pull in system library deps
%global __provides_exclude_from ^%{pwprefix}/.*$
%global __requires_exclude ^lib(ldacBT|ldacBT_ABR|wireplumber-0\\.6)\\.so.*$

Name:           aptx-adaptive-linux
Version:        %{ver}^%{commit_date}git.%{shortcommit}
Release:        1%{?dist}
Summary:        Clean-room aptX Adaptive codec for PipeWire and BlueZ
License:        LicenseRef-MITNC-1.0 AND MIT AND GPL-2.0-or-later AND Apache-2.0
URL:            https://github.com/AKS-LOGIC/aptx-adaptive-linux
Source0:        %{url}/archive/%{commit}/aptx-adaptive-linux-%{commit}.tar.gz
Source1:        https://gitlab.freedesktop.org/pipewire/pipewire/-/archive/%{pw_commit}/pipewire-%{pw_commit}.tar.bz2
Source2:        https://gitlab.freedesktop.org/pipewire/wireplumber/-/archive/%{wp_commit}/wireplumber-%{wp_commit}.tar.bz2
Source3:        https://www.kernel.org/pub/linux/bluetooth/bluez-%{bluez_ver}.tar.xz
Source4:        https://github.com/open-vela/external_libldac/archive/%{ldac_commit}.tar.gz#/libldac-%{ldac_commit}.tar.gz
Source10:       aptx-linkclock.service
Source11:       aptx-adaptive.tmpfiles.conf
Source13:       bluetooth-50-aptx-adaptive.conf
Source14:       pipewire-50-aptx-adaptive.conf
Source15:       pipewire-pulse-50-aptx-adaptive.conf
Source16:       wireplumber-50-aptx-adaptive.conf
# pipewire's ldac codec calls ldac_ABR_get_handle() without the libpath arg open-vela's libldac wants
Patch0:         pipewire-ldac-abr-libpath.patch
Packager:       Cypress Reed <cypress@fyralabs.com>

BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  meson >= 0.59
BuildRequires:  ninja-build
BuildRequires:  pkgconfig
BuildRequires:  python3
BuildRequires:  gettext
BuildRequires:  systemd-rpm-macros
BuildRequires:  pkgconfig(systemd)
BuildRequires:  pkgconfig(libsystemd)
BuildRequires:  pkgconfig(libudev)
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(libselinux)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(readline)
BuildRequires:  pkgconfig(opus)
BuildRequires:  pkgconfig(ncursesw)
BuildRequires:  pkgconfig(sndfile)
BuildRequires:  pkgconfig(libpulse)
BuildRequires:  pkgconfig(avahi-client)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xfixes)
BuildRequires:  pkgconfig(alsa)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(jack)
BuildRequires:  pkgconfig(bluez)
BuildRequires:  pkgconfig(sbc)
BuildRequires:  pkgconfig(libfreeaptx)
BuildRequires:  pkgconfig(fdk-aac)
BuildRequires:  pkgconfig(lc3)
BuildRequires:  pkgconfig(spandsp)
BuildRequires:  pkgconfig(ell)
BuildRequires:  pkgconfig(lua)

BuildSystem:    meson
BuildOption:    --prefix=%{pwprefix}
BuildOption:    --libdir=lib64
BuildOption:    --bindir=bin
BuildOption:    --sbindir=sbin
BuildOption:    --libexecdir=libexec
BuildOption:    --includedir=include
BuildOption:    --datadir=share
BuildOption:    --mandir=share/man
BuildOption:    --infodir=share/info
BuildOption:    --localedir=share/locale
BuildOption:    --sysconfdir=etc
BuildOption:    --localstatedir=var
BuildOption:    --sharedstatedir=var/lib
BuildOption:    --auto-features=auto
BuildOption:    -Dsession-managers=wireplumber
BuildOption:    -Dbluez5=enabled
BuildOption:    -Dbluez5-codec-aptx=enabled
BuildOption:    -Dbluez5-codec-ldac=enabled
BuildOption:    -Dbluez5-codec-ldac-dec=enabled
BuildOption:    -Dbluez5-plc-spandsp=enabled
BuildOption:    -Dpipewire-alsa=enabled
BuildOption:    -Dpw-cat=enabled
BuildOption:    -Dman=disabled
BuildOption:    -Ddocs=disabled
BuildOption:    -Dtests=disabled
BuildOption:    -Dinstalled_tests=disabled
BuildOption:    -Dgstreamer=disabled
BuildOption:    -Dgstreamer-device-provider=disabled
BuildOption:    -Dwireplumber:system-lua=true
BuildOption:    -Dwireplumber:doc=disabled
BuildOption:    -Dwireplumber:tests=false
BuildOption:    -Dwireplumber:dbus-tests=false
BuildOption:    -Dwireplumber:introspection=disabled

Requires:       bluez
Requires:       pipewire
Requires:       pipewire-pulseaudio
Requires:       wireplumber
Requires:       systemd

%description
Unofficial clean-room implementation of aptX Adaptive for Linux. The package
ships a private patched PipeWire %{pw_ver} and WirePlumber runtime under
%{pwprefix} with LDAC decode enabled, a patched BlueZ bluetoothd, the
standalone aptX Adaptive SPA codec plugin, the aptx-linkclock service, and
systemd drop-ins that point the distribution BlueZ, PipeWire and WirePlumber
services at the patched binaries. Distribution
PipeWire and BlueZ files are not replaced.

%prep
%setup -q -T -n pipewire-%{pw_commit} -b0 -b1 -b3 -b4
mkdir -p subprojects/wireplumber
tar -xf %{SOURCE2} -C subprojects/wireplumber --strip-components=1

for p in %{aptx_dir}/patches/pipewire/*.patch; do
    %{__patch} -p1 -i "$p"
done
%patch -P0 -p1
for p in %{aptx_dir}/patches/bluez/*.patch; do
    %{__patch} -p1 -d %{bluez_dir} -i "$p"
done

%conf -p
# libldac doesn't ship pkg-config files, but pipewire's meson looks for them
ldac_pc=%{builddir}/ldac-pc
mkdir -p "$ldac_pc"
for kind in enc dec; do
cat > "$ldac_pc/ldacBT-$kind.pc" <<EOF
libdir=%{ldac_dir}/gcc
includedir=%{ldac_dir}/inc
Name: ldacBT-$kind
Description: LDAC Bluetooth codec library
Version: %{ldac_ver}
Libs: -L\${libdir} -lldacBT
Libs.private: -lm
Cflags: -I\${includedir}
EOF
done
cat > "$ldac_pc/ldacBT-abr.pc" <<EOF
libdir=%{ldac_dir}/abr/gcc
includedir=%{ldac_dir}/abr/inc
Name: ldacBT-abr
Description: LDAC Bluetooth adaptive bitrate library
Version: %{ldac_ver}
Libs: -L\${libdir} -lldacBT_ABR
Libs.private: -lm
Cflags: -I\${includedir} -I%{ldac_dir}/inc
EOF
export PKG_CONFIG_PATH="$ldac_pc${PKG_CONFIG_PATH:+:$PKG_CONFIG_PATH}"

%conf -a
pushd %{bluez_dir}
%configure \
    --enable-external-ell \
    --enable-experimental \
    --enable-bap \
    --enable-bass \
    --enable-mcp \
    --enable-micp \
    --enable-csip \
    --enable-vcp \
    --disable-cups \
    --disable-mesh \
    --disable-nfc \
    --disable-tools \
    --disable-library \
    --disable-testing \
    --disable-hid2hci \
    --disable-manpages \
    --disable-obex \
    --with-systemdsystemunitdir=%{_unitdir} \
    --with-systemduserunitdir=%{_userunitdir}
popd

%build -p
# the libldac makefiles never pass LDFLAGS to the linker, so the flags ride along in LINKER
%make_build -C %{ldac_dir}/gcc -f libldacBT.mk \
    CC=%{__cc} CDEBUGFLAGS="%{build_cflags}" LINKER="%{__cc} %{build_ldflags}" \
    ENCODE_ONLY=FALSE DECODE_ONLY=FALSE
%make_build -C %{ldac_dir}/abr/gcc -f libldacBT_abr.mk \
    CC=%{__cc} CDEBUGFLAGS="%{build_cflags}" DEFINES= \
    LINKER="%{__cc} %{build_ldflags} -Wl,--no-as-needed"

%build -a
pushd %{bluez_dir}
# building bluetoothd directly skips automake's BUILT_SOURCES
%make_build src/builtin.h
%make_build src/bluetoothd
popd

aptx_make() {
    %make_build -C %{aptx_dir}/native "$@" \
        CC=%{__cc} \
        CFLAGS="%{build_cflags} -std=c11 -Wno-unused-parameter" \
        LDFLAGS="%{build_ldflags}" \
        PIPEWIRE=%{pw_dir}
}
aptx_make libaptx_clean.a libaptx_native.a tools/aptx-linkclock
# spa is header-only and the in-tree headers match the private runtime, unlike the system ones
aptx_make -C plugin \
    SPA_CFLAGS= SPA_LIBS= \
    SPA_PLUGINDIR=%{pwprefix}/lib64/spa-0.2

%install -a
pwroot=%{buildroot}%{pwprefix}

install -Dpm755 %{ldac_dir}/gcc/libldacBT.so.%{ldac_ver} -t "$pwroot/lib64"
%{__ln_s} -f libldacBT.so.%{ldac_ver} "$pwroot/lib64/libldacBT.so.2"
install -Dpm755 %{ldac_dir}/abr/gcc/libldacBT_ABR.so.2.0.0 -t "$pwroot/lib64"
%{__ln_s} -f libldacBT_ABR.so.2.0.0 "$pwroot/lib64/libldacBT_ABR.so.2"

rm -rf \
    "$pwroot/include" \
    "$pwroot/lib64/pkgconfig" \
    "$pwroot/share/doc" \
    "$pwroot/share/locale" \
    "$pwroot/share/bash-completion" \
    "$pwroot/share/zsh" \
    "$pwroot/share/fish" \
    "$pwroot/lib/systemd" \
    "$pwroot/etc"
rmdir "$pwroot/lib" 2>/dev/null || :

# pipewire puts this rule in the system udev dir even with a /opt prefix, and pipewire-alsa already owns it
rm -f %{buildroot}%{_udevrulesdir}/90-pipewire-alsa.rules

# the stock aptX provider stays as a passthrough fallback, and the adaptive plugin takes its slot
stock="$pwroot/lib64/spa-0.2/bluez5/libspa-codec-bluez5-aptx.so"
mv "$stock" "$stock.stock"

pushd %{aptx_dir}
install -Dpm755 native/plugin/libspa-codec-bluez5-aptx_adaptive.so "$stock"
install -Dpm644 wireplumber/90-aptx-adaptive-guard.conf -t "$pwroot/share/wireplumber/wireplumber.conf.d"
install -Dpm644 wireplumber/aptx-adaptive-guard.lua -t "$pwroot/share/wireplumber/scripts/aptx-linux"
install -Dpm755 native/tools/aptx-linkclock -t %{buildroot}%{_bindir}
install -Dpm755 %{bluez_dir}/src/bluetoothd -t %{buildroot}%{_libexecdir}/%{name}

popd

install -Dpm644 %{SOURCE10} -t %{buildroot}%{_unitdir}
install -Dpm644 %{SOURCE11} %{buildroot}%{_tmpfilesdir}/aptx-adaptive.conf
install -Dpm644 %{SOURCE13} %{buildroot}%{_unitdir}/bluetooth.service.d/50-aptx-adaptive.conf
install -Dpm644 %{SOURCE14} %{buildroot}%{_userunitdir}/pipewire.service.d/50-aptx-adaptive.conf
install -Dpm644 %{SOURCE15} %{buildroot}%{_userunitdir}/pipewire-pulse.service.d/50-aptx-adaptive.conf
install -Dpm644 %{SOURCE16} %{buildroot}%{_userunitdir}/wireplumber.service.d/50-aptx-adaptive.conf
sed -i \
    -e 's|@PWPREFIX@|%{pwprefix}|g' \
    -e 's|@LIBEXECDIR@|%{_libexecdir}/%{name}|g' \
    %{buildroot}%{_unitdir}/bluetooth.service.d/50-aptx-adaptive.conf \
    %{buildroot}%{_userunitdir}/*.service.d/50-aptx-adaptive.conf

lic=%{buildroot}%{_licensedir}/%{name}
install -Dpm644 %{aptx_dir}/LICENSE -t "$lic"
install -Dpm644 %{aptx_dir}/LEGAL.md -t "$lic"
install -Dpm644 %{bluez_dir}/COPYING "$lic/COPYING.BlueZ"
install -Dpm644 COPYING "$lic/COPYING.PipeWire"
install -Dpm644 subprojects/wireplumber/LICENSE "$lic/LICENSE.WirePlumber"
install -Dpm644 %{ldac_dir}/LICENSE "$lic/LICENSE.libldac"
install -Dpm644 %{ldac_dir}/NOTICE "$lic/NOTICE.libldac"
install -Dpm644 %{aptx_dir}/README.md -t %{buildroot}%{_docdir}/%{name}

%post
%systemd_post aptx-linkclock.service
%tmpfiles_create %{_tmpfilesdir}/aptx-adaptive.conf
systemctl try-restart bluetooth.service >/dev/null 2>&1 || :

%preun
%systemd_preun aptx-linkclock.service

%postun
%systemd_postun_with_restart aptx-linkclock.service

%files
%license %{_licensedir}/%{name}/
%doc %{_docdir}/%{name}/
%{_bindir}/aptx-linkclock
%{_libexecdir}/%{name}/
%{_unitdir}/aptx-linkclock.service
%{_unitdir}/bluetooth.service.d/50-aptx-adaptive.conf
%{_tmpfilesdir}/aptx-adaptive.conf
%{_userunitdir}/pipewire.service.d/50-aptx-adaptive.conf
%{_userunitdir}/pipewire-pulse.service.d/50-aptx-adaptive.conf
%{_userunitdir}/wireplumber.service.d/50-aptx-adaptive.conf
%{pwprefix}/

%changelog
* Fri Dec 25 2026 Cypress Reed <cypress@fyralabs.com>
- Initial package
