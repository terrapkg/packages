%global appid com.collaboraoffice.Office
%global ver 26.04.6.4
%global tagrel 2
%global srctag coda-%{ver}-%{tagrel}
%global lodir %{_libdir}/collaboraoffice

%global debug_package %{nil}
%global _lto_cflags %{nil}
%global __brp_mangle_shebangs %{nil}

%global _pkg_extra_ldflags -fuse-ld=lld

%global __provides_exclude_from ^%{lodir}/.*$
%define __requires_exclude %(cat %{_builddir}/%{name}-requires-exclude 2>/dev/null)

Name:           collabora-office
Version:        %{ver}^%{tagrel}
Release:        1%{?dist}
Summary:        Office suite based on Collabora Online and LibreOffice technology
License:        MPL-2.0 AND LGPL-3.0-or-later AND Apache-2.0 AND BSD-3-Clause AND MIT
URL:            https://www.collaboraoffice.com
Source0:        https://github.com/CollaboraOnline/online.mirror/archive/refs/tags/%{srctag}.tar.gz
Patch0:         openssl4-const-x509-name.patch

ExclusiveArch:  x86_64 aarch64

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  bison
BuildRequires:  desktop-file-utils
BuildRequires:  flex
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  git-core
BuildRequires:  gperf
# genbrk, genccode and gencmn
BuildRequires:  icu
BuildRequires:  terra-appstream-helper
BuildRequires:  libtool
BuildRequires:  lld
BuildRequires:  make
BuildRequires:  nasm
BuildRequires:  nodejs-npm
BuildRequires:  patch
BuildRequires:  perl(Archive::Zip)
BuildRequires:  perl(Digest::MD5)
BuildRequires:  perl(FindBin)
BuildRequires:  perl(JSON::PP)
BuildRequires:  pkgconfig
BuildRequires:  python3-devel
BuildRequires:  python3-lxml
BuildRequires:  python3-polib
BuildRequires:  python3-setuptools
BuildRequires:  rsync
BuildRequires:  unzip
BuildRequires:  wget
BuildRequires:  zip

# Engine, matching the --with-system-* switches in CPLinuxQtFlatpak.conf
BuildRequires:  cppunit-devel
BuildRequires:  hunspell-devel
BuildRequires:  hyphen-devel
BuildRequires:  libcurl-devel
BuildRequires:  libicu-devel
BuildRequires:  libxslt-devel
BuildRequires:  mythes-devel
BuildRequires:  pkgconfig(expat)
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(graphite2)
BuildRequires:  pkgconfig(harfbuzz)
BuildRequires:  pkgconfig(harfbuzz-icu)
BuildRequires:  pkgconfig(lcms2)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(libtiff-4)
BuildRequires:  pkgconfig(libwebp)
BuildRequires:  pkgconfig(libxml-2.0)
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(nss)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(zlib)

# Qt app
BuildRequires:  libcap-devel
BuildRequires:  pam-devel
BuildRequires:  qt6-linguist
BuildRequires:  pkgconfig(Qt6Core)
BuildRequires:  pkgconfig(Qt6DBus)
BuildRequires:  pkgconfig(Qt6PrintSupport)
BuildRequires:  pkgconfig(Qt6WebChannel)
BuildRequires:  pkgconfig(Qt6WebEngineCore)
BuildRequires:  pkgconfig(Qt6WebEngineWidgets)
BuildRequires:  pkgconfig(Qt6WebSockets)
BuildRequires:  pkgconfig(Qt6Widgets)

Requires:       hicolor-icon-theme
# The app shells out to the openssl CLI to mint its loopback certificate.
Requires:       openssl
Recommends:     hunspell-en-US
Recommends:     hyphen-en
Recommends:     mythes-en
Recommends:     google-carlito-fonts
Recommends:     google-crosextra-caladea-fonts
Recommends:     liberation-fonts

Packager:       Cypress Reed <cypress@fyralabs.com>

%description
Collabora Office is a desktop office suite built on Collabora Online and
LibreOffice technology. It edits text documents, spreadsheets, presentations,
and drawings in OpenDocument and Microsoft Office formats, with the Collabora
Online interface running in a Qt WebEngine window.

%prep
%autosetup -p1 -n online.mirror-%{srctag}

git clone --depth=1 --branch=%{srctag} \
    https://gerrit.collaboraoffice.com/translations engine/translations

%conf
pushd engine
for i in $CFLAGS; do
    case "$i" in
        -pipe|-Wall|-Werror*|-fexceptions) continue;;
    esac
    ARCH_FLAGS="$ARCH_FLAGS $i"
done
CFLAGS="$ARCH_FLAGS" CXXFLAGS="$ARCH_FLAGS" \
LDFLAGS="$(echo "$LDFLAGS" | sed 's/-specs=[^ ]*redhat-hardened-ld[^ ]*//g')" \
./autogen.sh \
    --with-distro=CPLinuxQtFlatpak \
    --prefix=$(pwd)/inst \
    --with-parallelism=%{_smp_build_ncpus} \
    --enable-symbols=no \
    --without-package-format
%__make
%__make distro-pack-install
popd

autoreconf -vfi
%configure \
    --enable-qtapp \
    --disable-server \
    --disable-werror \
    --enable-ld \
    --with-lo-builddir=$(pwd)/engine \
    --with-lokit-path=$(pwd)/engine/include \
    --with-lo-path=%{lodir} \
    --with-vendor="Collabora Productivity Limited" \
    --with-app-name="Collabora Office" \
    --with-info-url=https://collaboraoffice.com/

cp browser/npm-shrinkwrap.json browser/package-lock.json

%build
%make_build

%install
mkdir -p %{buildroot}%{lodir}
cp -a engine/inst/lib/collaboraoffice/. %{buildroot}%{lodir}/

%make_install
%terra_appstream -o qt/%{appid}.metainfo.xml

python3 scripts/insert-coda-license.py \
    %{buildroot}%{lodir}/LICENSE.html CODA-THIRDPARTYLICENSES.html

find %{buildroot}%{lodir} \( -name '*.so' -o -name '*.so.*' \) -printf '%%f\n' | sort -u \
    | sed 's/\./\\./g; s/$/.*/' | paste -sd'|' \
    | sed 's/^/^(/; s/$/)$/' > %{_builddir}/%{name}-requires-exclude

%check
%desktop_file_validate %{buildroot}%{_appsdir}/%{appid}.desktop

%files
%license COPYING CODA-THIRDPARTYLICENSES.html
%doc README.md
%{_bindir}/coda-qt
%{lodir}/
%{_datadir}/coolwsd/
%{_datadir}/coda-qt/
%{_appsdir}/%{appid}.desktop
%{_metainfodir}/%{appid}.metainfo.xml
%{_iconsdir}/hicolor/*/apps/%{appid}.startcenter.*

%changelog
* Fri Jan 01 2027 Cypress Reed <cypress@fyralabs.com> - 26.04.6.4^2-1
- Remove separate brand source, get version from git tags, remove unnecessary comments, update versioning.

* Wed Oct 28 2026 Cypress Reed <cypress@fyralabs.com> - 26.04.4.3-1
- Initial package
