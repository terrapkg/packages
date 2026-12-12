%define buildforkernels akmod
%global modulename       logitech-trueforce
# Out-of-tree kmod: no separate debug/debugsource package.
%global debug_package %{nil}

%global commonname logitech-trueforce
%global dkmsname dkms-%{modulename}

Name:           %{modulename}-kmod
Version:        0.43.6
Release:        2%{?dist}
Summary:        Kernel module for Logitech racing wheels (RS50, G PRO, G923)
License:        GPL-2.0-only
URL:            https://github.com/mescon/logitech-trueforce-linux-driver
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz
Packager:       Luan Oliveira <luanv.oliveira@outlook.com>
ExclusiveArch:  x86_64
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  kmodtool

Requires:       akmods
Requires:       %{modulename} = %{?epoch:%{epoch}:}%{version}
Requires:       gcc
Requires:       make
Requires:       kernel-devel
Conflicts:      dkms-%{modulename}

Provides:       logitech-rs50-linux-driver-kmod = 1.0^20260907git.63812bb-100%{?dist}
Provides:       akmod-logitech-rs50-linux-driver = 1.0^20260907git.63812bb-100%{?dist}
Obsoletes:      logitech-rs50-linux-driver-kmod <= 1.0^20260907git.63812bb-1%{?dist}
Obsoletes:      akmod-logitech-rs50-linux-driver <= 1.0^20260907git.63812bb-1%{?dist}

# Two build modes from one spec, selected by whether `kernels` is defined:
#   * kernels defined      -> compile per-kernel kmod-%%{modulename}-<kver>
#     packages for exactly those kernels. This is the toolbox / atomic
#     static-kmod path (see the wiki's Installation page); it needs
#     kernel-devel for each listed kernel but no RPM Fusion buildsys.
#   * kernels NOT defined   -> emit the akmod-%%{modulename} package only. It
#     embeds the SRPM and rebuilds on the user's machine via the akmods
#     service, so it needs no kernel-devel at build time. This is the COPR
#     path: one build serves every kernel the user ever runs.
Source1:        com.github.logitech-trueforce-linux-driver.metainfo.xml
%if !0%{?kernels:1}
BuildRequires:  systemd-rpm-macros
BuildRequires:  sed
%endif

%{expand:%(kmodtool --target %{_target_cpu} --repo terrapkg.com --kmodname %{modulename} %{?buildforkernels:--%{buildforkernels}} %{?kernels:--for-kernels "%{?kernels}"} 2>/dev/null)}

%description
Out-of-tree kernel module (hid-logitech-dd) for Logitech direct-drive
racing wheels: force feedback, TrueForce texture routing, and G Hub-
equivalent settings via sysfs. Scoped to the direct-drive wheel USB IDs
(RS50 c276, G PRO c272/c268); it coexists with the in-tree
hid-logitech-hidpp, which continues to serve every other Logitech device.

# Akmods rebuilds with kernels defined; do not rebuild or reinstall userspace packages.
%if !0%{?kernels:1}
%package -n %{commonname}
Summary:        kernel driver for Logitech racing wheels (RS50, G PRO, G923)
License:        GPL-2.0-only
BuildArch:      noarch
Recommends:     logi-wheel
Recommends:     usb_modeswitch
Requires: ((%{commonname}-kmod = %{?epoch:%{epoch}:}%{version}) if akmods)
Requires: ((dkms-%{commonname} = %{?epoch:%{epoch}:}%{version}) if dkms)
Requires: ((%{commonname}-kmod = %{?epoch:%{epoch}:}%{version}) or (dkms-%{commonname} = %{?epoch:%{epoch}:}%{version}))
Provides:       %{commonname}-kmod-common = %{?epoch:%{epoch}:}%{version}
Provides:       logitech-rs50-linux-driver = 1.0^20260907git.63812bb-100%{?dist}
Provides:       logitech-rs50-linux-driver-kmod-common = 1.0^20260907git.63812bb-100%{?dist}
Provides:       akmod-logitech-rs50-linux-driver = 1.0^20260907git.63812bb-100%{?dist}
Provides:       dkms-logitech-rs50-linux-driver = 1.0^20260907git.63812bb-100%{?dist}
Obsoletes:      logitech-rs50-linux-driver <= 1.0^20260907git.63812bb-1%{?dist}
Obsoletes:      logitech-rs50-linux-driver-kmod-common <= 1.0^20260907git.63812bb-1%{?dist}
Obsoletes:      dkms-logitech-rs50-linux-driver <= 1.0^20260907git.63812bb-1%{?dist}
Obsoletes:      akmod-logitech-rs50-linux-driver <= 1.0^20260907git.63812bb-1%{?dist}

%description -n %{commonname}
Force feedback, TrueForce texture routing, and G HUB-equivalent settings
exposed through sysfs for the Logitech RS50 and G PRO direct-drive racing
wheels. DKMS builds and installs the module (hid-logitech-dd) for the running
kernel and rebuilds it on kernel upgrades.

The module is scoped to the direct-drive wheel USB IDs (c276 RS50 native, c272
G PRO Xbox/PC and RS50 compat, c268 G PRO PS/PC) and coexists with the in-tree
hid-logitech-hidpp driver, which continues to serve every other Logitech
device, so no blacklist is needed.

TrueForce in Proton sims additionally needs Logitech's proprietary signed SDK
DLLs, which are not shipped by this package; see the bundled Getting Started
guide.

%package -n %{dkmsname}
Summary:         DKMS kernel driver for Logitech racing wheels (RS50, G PRO, G923)
License:         GPL-2.0-only
Requires:        gcc
Requires:        make
Requires:        dkms >= 2.1.0.0
Requires(post):  dkms
Requires(preun): dkms
Requires:        kernel-devel
Requires:        gcc
Requires:        make
Provides:        dkms-logitech-trueforce = %{?epoch:%{epoch}:}%{version}
Requires:        %{modulename}-kmod-common = %{?epoch:%{epoch}:}%{version}
Provides:       dkms-logitech-rs50-linux-driver = 1.0^20260907git.63812bb-100%{?dist}
Obsoletes:      dkms-logitech-rs50-linux-driver <= 1.0^20260907git.63812bb-1%{?dist}
Provides:       %{modulename}-kmod = %{?epoch:%{epoch}:}%{version}-%{release}
Conflicts:      akmod-%{modulename}

%description -n %{dkmsname}
dkms-%{modulename} builds and installs the kernel module for the running kernel.
%endif

%prep
%setup -q -n logitech-trueforce-linux-driver-%{version}
# One build tree per target kernel (kmodtool convention).
for kver in %{?kernel_versions}; do
    cp -a mainline _kmod_build_${kver%%___*}
    echo "v%{version}" > _kmod_build_${kver%%___*}/.git_hash
done

%build
for kver in %{?kernel_versions}; do
    make -C "${kver##*___}" M="$PWD/_kmod_build_${kver%%___*}" modules
done

%if !0%{?kernels:1}
# Nothing to compile here for the DKMS package: DKMS builds the module on
# the target machine. The userspace companions do build here, including
# logi-wheel-gui (the Slint GUI): both openSUSE and Fedora ship a rustc new
# enough for its MSRV, so unlike packaging/debian/rules no version guard
# is needed.
%endif

%install
for kver in %{?kernel_versions}; do
    install -D -m 0644 _kmod_build_${kver%%___*}/hid-logitech-dd.ko \
        "%{buildroot}%{kmodinstdir_prefix}/${kver%%___*}/%{kmodinstdir_postfix}/hid-logitech-dd.ko"
done
%{?akmod_install}

%if !0%{?kernels:1}
# Module source DKMS compiles, under /usr/src (the .c keeps its historical
# name; Kbuild emits hid-logitech-dd.ko).
install -d %{buildroot}%{_usrsrc}/%{modulename}-%{version}
# dd-lg4ff.c/.h carry the ported classic force-feedback engine for the
# G923 (c266/c267); the Kbuild links it into the same hid-logitech-dd.ko.
install -m 0644 mainline/*.{c,h} mainline/Kbuild mainline/Makefile \
    %{buildroot}%{_usrsrc}/%{modulename}-%{version}/

sed 's/@PKGVER@/%{version}/' packaging/aur/logitech-trueforce-dkms/dkms.conf \
    > %{buildroot}%{_usrsrc}/%{modulename}-%{version}/dkms.conf
echo "v%{version}" > %{buildroot}%{_usrsrc}/%{modulename}-%{version}/.git_hash
# udev rules: hand the wheel's sysfs + hidraw nodes, and /dev/uhid for the
# logi-ffb virtual-device proxy, to the input group. All three ship with
# the driver package.

# udev rules: hand the wheel's sysfs + hidraw nodes, and /dev/uhid for the
# logi-ffb virtual-device proxy, to the input group. All three ship with
# the driver package.
install -D -m 0644 udev/70-logitech-trueforce.rules \
    %{buildroot}%{_prefix}/lib/udev/rules.d/70-logitech-trueforce.rules
install -D -m 0644 udev/71-logi-ffb-uhid.rules \
    %{buildroot}%{_prefix}/lib/udev/rules.d/71-logi-ffb-uhid.rules
# G923 (c266/c267/c26e) driver pre-emption: PID-scoped rebind rule plus a
# softdep/blacklist hint (see the file for why the fork blacklist is safe).
install -D -m 0644 udev/72-logitech-g923-rebind.rules \
    %{buildroot}%{_prefix}/lib/udev/rules.d/72-logitech-g923-rebind.rules
# Xbox editions (G923 c26d, RS50 c275) boot-mode switch: needs usb_modeswitch
# (Recommends above), a no-op without it.
install -D -m 0644 udev/73-logitech-xbox-modeswitch.rules \
    %{buildroot}%{_prefix}/lib/udev/rules.d/73-logitech-xbox-modeswitch.rules
install -D -m 0644 packaging/modprobe.d/hid-logitech-dd.conf \
    %{buildroot}%{_sysconfdir}/modprobe.d/hid-logitech-dd.conf

install -Dm644 %{SOURCE1} %{buildroot}%{_datadir}/metainfo/com.github.logitech-trueforce-linux-driver.metainfo.xml
%endif

%if !0%{?kernels:1}
%files -n %{commonname}
%license COPYING
%doc README.md
%{_prefix}/lib/udev/rules.d/70-logitech-trueforce.rules
%{_prefix}/lib/udev/rules.d/71-logi-ffb-uhid.rules
%{_prefix}/lib/udev/rules.d/72-logitech-g923-rebind.rules
%{_prefix}/lib/udev/rules.d/73-logitech-xbox-modeswitch.rules
%config(noreplace) %{_sysconfdir}/modprobe.d/hid-logitech-dd.conf
%{_datadir}/metainfo/com.github.logitech-trueforce-linux-driver.metainfo.xml

%files -n %{dkmsname}
%license COPYING
%{_usrsrc}/%{modulename}-%{version}/

%post -n %{dkmsname}
dkms add -m %{modulename} -v %{version} --rpm_safe_upgrade >/dev/null 2>&1 || :
# Build + install for the running kernel if its headers are present; never
# fail the package install if they are not (the user can build later).
if dkms build -m %{modulename} -v %{version} >/dev/null 2>&1; then
    dkms install -m %{modulename} -v %{version} --force >/dev/null 2>&1 || :
fi

%preun -n %{dkmsname}
dkms remove -m %{modulename} -v %{version} --all --rpm_safe_upgrade >/dev/null 2>&1 || true
%endif

%changelog
* Sat Dec 12 2026 Kyle Gospodnetich <me@kylegospodneti.ch> - 0.43.6-2
- Combined akmod and dkms packages into single build

* Wed Sep 2 2026 luan Oliveira <luanv.oliveira@outlook.com> - 0.39.2-1
- ported to terra

* Sun Jul 26 2026 mescon <5875228+mescon@users.noreply.github.com> - 0.20.0-1
- Renamed the userspace subpackages: logi-dd -> logi-wheel, logi-dd-gui ->
  logi-wheel-gui ("dd" meant direct-drive, but the app now also covers the
  gear-driven G923). Provides/Obsoletes on the old names move existing
  installs over automatically.

* Mon Jul 20 2026 mescon <5875228+mescon@users.noreply.github.com> - 0.16.1-1
- Build the Rust workspace offline against vendored crate dependencies
  (new Source1 tarball produced by the publish workflow): OBS builders
  have no network access, so the previous cargo build failed to resolve
  index.crates.io and the repository kept serving stale binaries.

* Sat Jul 18 2026 mescon <5875228+mescon@users.noreply.github.com> - 0.15.0-1
- Ship the userspace ecosystem as layered subpackages: logi-dd (settings
  TUI, logi-ffb DirectInput force-feedback proxy, logi-tf-sim
  simulated-TrueForce daemon, and the TrueForce SDK shim installer;
  requires the driver package, which now carries both udev rules) and
  logi-dd-gui (graphical settings app, GPL-3.0-or-later, with desktop
  entry, icon, and the GUI's windowing/rendering runtime dependencies;
  requires logi-dd). Built from the userspace/logi-dd Rust workspace.
