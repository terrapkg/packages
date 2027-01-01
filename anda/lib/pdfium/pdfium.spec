%global chrome_major 159
%global branch 8154
%global commit 0e1e2a6f7b72d979f6771d922c61c3c52323632a
%global build_commit 0c62137b8623a3fab2c6aa5d7c94f719b3aa31f6
%global abseil_commit 56722f9eb6f40fb1a140caffd36e8f1f61b57aaf
%global simdutf_commit f7356eed293f8208c40b3c1b344a50bd70971983

# the gn build archives everything into thin archives, which doesn't mix well with gcc lto
%global _lto_cflags %{nil}
%global _pkg_extra_ldflags -fuse-ld=lld

Name:           pdfium
Version:        %{chrome_major}.0.%{branch}.0
Release:        1%{?dist}
Summary:        PDF rendering library from the Chromium project
License:        BSD-3-Clause AND Apache-2.0 AND MIT AND LicenseRef-Fedora-Public-Domain
URL:            https://pdfium.googlesource.com/pdfium
Source0:        %{url}/+archive/%{commit}.tar.gz#/pdfium-%{commit}.tar.gz
Source1:        https://chromium.googlesource.com/chromium/src/build.git/+archive/%{build_commit}.tar.gz#/chromium-build-%{build_commit}.tar.gz
Source2:        https://chromium.googlesource.com/chromium/src/third_party/abseil-cpp.git/+archive/%{abseil_commit}.tar.gz#/abseil-cpp-%{abseil_commit}.tar.gz
Source3:        https://chromium.googlesource.com/chromium/src/third_party/simdutf/+archive/%{simdutf_commit}.tar.gz#/simdutf-%{simdutf_commit}.tar.gz
Source10:       libpdfium.pc.in
Source11:       icu.gn
Source12:       highway.gn
Source13:       dragonbox.gn

BuildRequires:  gcc-c++
BuildRequires:  gn
BuildRequires:  ninja-build
BuildRequires:  lld
BuildRequires:  python3
BuildRequires:  patchelf
BuildRequires:  pkgconfig
BuildRequires:  dragonbox-devel
BuildRequires:  fast_float-devel
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(harfbuzz-subset)
BuildRequires:  pkgconfig(icu-uc)
BuildRequires:  pkgconfig(lcms2)
BuildRequires:  pkgconfig(libhwy)
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(libopenjp2)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  terra-srpm-macros

Provides:       bundled(abseil-cpp)
Provides:       bundled(agg) = 2.3
Provides:       bundled(bigint)
Provides:       bundled(simdutf)

Packager:       Cypress Reed <cypress@fyralabs.com>

%description
PDFium is the PDF rendering engine used by Chromium. This build has
JavaScript (V8) and XFA forms support disabled.

%package devel
%pkg_devel_files

%prep
%autosetup -c -n pdfium-%{commit}

mkdir -p build third_party/abseil-cpp third_party/simdutf
tar -xzf %{SOURCE1} -C build
tar -xzf %{SOURCE2} -C third_party/abseil-cpp
tar -xzf %{SOURCE3} -C third_party/simdutf

cat > build/config/gclient_args.gni <<'EOF'
build_with_chromium = false
checkout_android = false
checkout_libpng = false
checkout_skia = false
android_ndk_version = ""
EOF

# link abseil statically into libpdfium.so and keep its symbols hidden instead of exporting them
sed -i \
    -e 's/^component("absl")/static_library("absl")/' \
    -e 's/if (is_component_build)/if (false)/' \
    third_party/abseil-cpp/BUILD.gn
sed -i 's/if (is_component_build)/if (false)/' third_party/abseil-cpp/absl.gni

mkdir -p third_party/icu
install -pm644 %{SOURCE11} third_party/icu/BUILD.gn
install -pm644 %{SOURCE12} third_party/highway/BUILD.gn
# Fedora ships dragonbox headers in a versioned dir with no pkg-config file
dragonbox_incdir=$(echo %{_includedir}/dragonbox-*)
test -f "$dragonbox_incdir/dragonbox/dragonbox.h"
sed "s|@DRAGONBOX_INCLUDEDIR@|$dragonbox_incdir|" %{SOURCE13} > third_party/dragonbox/BUILD.gn

mkdir -p bundled-licenses
cp -p third_party/abseil-cpp/LICENSE bundled-licenses/abseil-cpp-LICENSE
cp -p third_party/simdutf/LICENSE bundled-licenses/simdutf-LICENSE
cp -p third_party/agg23/copying bundled-licenses/agg23-copying
cp -p third_party/bigint/LICENSE bundled-licenses/bigint-LICENSE

# pdfium includes these by their bundled path with no USE_SYSTEM_* switch, so point the paths at the system headers
mkdir -p third_party/highway/src third_party/fast_float/src/include
ln -s %{_includedir}/hwy third_party/highway/src/hwy
ln -s %{_includedir}/fast_float third_party/fast_float/src/include/fast_float

# we never build the tests, but gn still resolves this dep at gen time
sed -i '\|"//third_party/test_fonts",|d' testing/BUILD.gn

# as a component the system harfbuzz shim would become an empty libharfbuzz.so that libpdfium links against
sed -i '0,/component("harfbuzz")/s//group("harfbuzz")/' third_party/harfbuzz/BUILD.gn

# the public deps on libjpeg_turbo headers only make sense for the bundled copy
sed -i '\|//third_party/libjpeg_turbo:libjpeg_headers|d' core/fxcodec/BUILD.gn

%build
%set_build_flags
export CC=gcc CXX=g++ AR=ar NM=nm
export BUILD_CC=gcc BUILD_CXX=g++ BUILD_AR=ar BUILD_NM=nm
export BUILD_CFLAGS="$CFLAGS" BUILD_CXXFLAGS="$CXXFLAGS" BUILD_LDFLAGS="$LDFLAGS"

gn_args=(
    'custom_toolchain="//build/toolchain/linux/unbundle:default"'
    'host_toolchain="//build/toolchain/linux/unbundle:default"'
    'is_clang=false'
    'is_debug=false'
    'is_component_build=true'
    'symbol_level=0'
    'treat_warnings_as_errors=false'
    'use_sysroot=false'
    'use_custom_libcxx=false'
    'use_siso=false'
    'pdf_is_standalone=true'
    'pdf_enable_v8=false'
    'pdf_enable_xfa=false'
    'pdf_enable_brotli=false'
    'pdf_use_libyuv=false'
    'pdf_use_partition_alloc=false'
    'pdf_bundle_freetype=false'
    'use_system_freetype=true'
    'use_system_harfbuzz=true'
    'use_system_lcms2=true'
    'use_system_libjpeg=true'
    'use_system_libopenjpeg2=true'
    'use_system_libpng=true'
    'use_system_zlib=true'
)

gn gen out/Release --script-executable=%{python3} --args="${gn_args[*]}"
%ninja_build -C out/Release pdfium

%install
install -Dpm755 out/Release/libpdfium.so %{buildroot}%{_libdir}/libpdfium.so.%{version}
# pdfium has no stable ABI, so the soname carries the full version. pypdfium2 also reads the version from it.
patchelf --set-soname libpdfium.so.%{version} %{buildroot}%{_libdir}/libpdfium.so.%{version}
ln -s libpdfium.so.%{version} %{buildroot}%{_libdir}/libpdfium.so

install -d %{buildroot}%{_includedir}/pdfium/cpp
install -pm644 public/*.h %{buildroot}%{_includedir}/pdfium/
install -pm644 public/cpp/*.h %{buildroot}%{_includedir}/pdfium/cpp/

install -d %{buildroot}%{_libdir}/pkgconfig
sed -e 's|@PREFIX@|%{_prefix}|' \
    -e 's|@LIBDIR@|%{_libdir}|' \
    -e 's|@INCLUDEDIR@|%{_includedir}/pdfium|' \
    -e 's|@VERSION@|%{version}|' \
    %{SOURCE10} > %{buildroot}%{_libdir}/pkgconfig/libpdfium.pc

%files
%license LICENSE bundled-licenses/*
%doc README.md
%{_libdir}/libpdfium.so.%{version}

%changelog
* Thu Dec 17 2026 Cypress Reed <cypress@fyralabs.com>
- Initial commit
