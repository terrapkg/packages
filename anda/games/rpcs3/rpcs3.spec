# RPCS3 builds often break with GCC
%global toolchain clang
# Define which LLVM/Clang version RPCS3 needs
%if 0%{?fedora} >= 47
%global llvm_major 23
%global __cc clang-%{llvm_major}
%global __cxx clang++-%{llvm_major}
%endif
# GLIBCXX_ASSERTIONS is known to break RPCS3
%global build_cflags %(echo "%{__build_flags_lang_c}" | sed 's|-Wp,-D_GLIBCXX_ASSERTIONS ||g') %{?_distro_extra_cflags}
%global build_cxxflags %(echo "%{__build_flags_lang_cxx}" | sed 's|-Wp,-D_GLIBCXX_ASSERTIONS ||g') %{?_distro_extra_cflags}
%global commit 10714e5f6158ae72c1cd444dda3d524ce29b156b
%global ver 0.0.44-20699
# Submodule sources
%global submodule_3rdparty_7zip_7zip                         d3296e39e1f1f92c7b41c0c3848e65640428d42d
%global submodule_3rdparty_FAudio                            fc207d37223bc93d8e00e0db6f679b289d08e8e3
%global submodule_3rdparty_GPUOpen_VulkanMemoryAllocator     0f1a757da579831283413295cc7f3b47eb521c77
%global submodule_3rdparty_OpenAL_openal_soft                96c394c825beb5984264530106f1298083713b32
%global submodule_3rdparty_OpenXR_OpenXR_SDK                 24a1f2b92d212501a2b1b8d30ffd53abf55fcfa8
%global submodule_3rdparty_SoundTouch_soundtouch             a0fba77b6f9cfbdb71f8bbec58b6ac4e5e3b1097
%global submodule_3rdparty_asmjit_asmjit                     416f7356967c1f66784dc1580fe157f9406d8bff
%global submodule_3rdparty_cubeb_cubeb                       484857522c73318c06f18ba0a3e17525fa98c608
%global submodule_3rdparty_curl_curl                         3163ec065643ba20709f190111f42c3e1fe95273
%global submodule_3rdparty_discord_rpc_discord_rpc           fb04b1766bbbe7d2f47985b8b82fded0366efdf9
%global submodule_3rdparty_feralinteractive_feralinteractive c54d6d4243b0dd0afcb49f2c9836d432da171a2b
%global submodule_3rdparty_ffmpeg                            649d9d9353184a17ae78d9df4a6fbbe7456f0428
%global submodule_3rdparty_fusion_fusion                     1c688c3e924e22b3173c4475b334a9f2cf48f551
%global submodule_3rdparty_glslang_glslang                   f0bd0257c308b9a26562c1a30c4748a0219cc951
%global submodule_3rdparty_hidapi_hidapi                     750c87abb03282a237297052b84522e6bb3c0616
%global submodule_3rdparty_libpng_libpng                     cd952f49f95bb27154ae77dbb103032d95f6e580
%global submodule_3rdparty_libsdl_org_SDL                    4efb4a0d95e8187a77f2574d197e6843e483c5bf
%global submodule_3rdparty_libusb_libusb                     87a55632db62c9bdc58cd31d3ccfa673f1bb017f
%global submodule_3rdparty_llvm_llvm                         5b10d2d74929eae78912771222c9855af97496f4
%global submodule_3rdparty_miniupnp_miniupnp                 d66872e34d9ff83a07f8b71371b13419b2089953
%global submodule_3rdparty_protobuf_protobuf                 edaa823d8b36a8656d7b2b9241b7d0bfe50af878
%global submodule_3rdparty_pugixml                           c8033ce9d039e7f9d134877c363397b3cfe20816
%global submodule_3rdparty_rtmidi_rtmidi                     7e31b5bfcc9350058fbaf81d62a8eb39dd29c5f7
%global submodule_3rdparty_stblib_stb                        013ac3beddff3dbffafd5177e7972067cd2b5083
%global submodule_3rdparty_wolfssl_wolfssl                   3c5eead44904df64e6a5a1f4ebdce377d35a849a
%global submodule_3rdparty_yaml_cpp_yaml_cpp                 51a5d623e3fde1f58829a56ba910f1cb33596222
%global submodule_3rdparty_zlib_zlib                         99623ef7097352da7993ba614161fd6a311e046e
%global submodule_3rdparty_zstd_zstd                         916e8e70b33317d469a41ee837e47317807815c8

Name:           rpcs3
Version:        %(echo %{ver} | sed 's/-/^/g')
Release:        1%{?dist}
Summary:        PlayStation 3 emulator and debugger
# Submodule hell
SourceLicense:  Apache-2.0 AND (Apache-2.0 WITH LLVM-exception OR NCSA) AND (BSD-2-Clause AND BSD-3-Clause AND GPL-3.0-or-later AND Apache-2.0) AND BSD-3-Clause AND (BSD-3-Clause OR GPL-2.0-only) AND curl AND GPL-2.0-only AND GPL-3.0-only AND (GPL-3.0-only OR BSD-3-Clause) AND GPL-3.0-or-later AND (ISC AND LicenseRef-Callaway-BSD AND LicenseRef-Callaway-MIT) AND (LGPL-2.0-or-later AND BSD-3-Clause AND GPL-2.0-or-later AND Apache-2.0 AND (LGPL-2.0-or-later AND BSD-3-Clause) AND (MIT WITH fmt-exception) AND NCL AND MIT AND LicenseRef-Fedora-Public-Domain) AND LGPL-2.1-or-later AND LicenseRef-Callaway-BSD AND MIT AND (MIT AND BSD-3-Clause) AND ((MIT OR Unlicense) AND (LicenseRef-Fedora-Public-Domain OR LicenseRef-Fedora-UltraPermissive)) AND Zlib AND (Zlib and Apache-2.0 and MIT and BSD-3-Clause)
License:        GPL-2.0-only
URL:            https://rpcs3.net
Source0:        https://github.com/RPCS3/rpcs3/archive/%{commit}/%{name}-%{commit}.tar.gz
Source1:        https://github.com/ip7z/7zip/archive/%{submodule_3rdparty_7zip_7zip}.tar.gz
Source2:        https://github.com/FNA-XNA/FAudio/archive/%{submodule_3rdparty_FAudio}.tar.gz
Source3:        https://github.com/GPUOpen-LibrariesAndSDKs/VulkanMemoryAllocator/archive/%{submodule_3rdparty_GPUOpen_VulkanMemoryAllocator}.tar.gz
Source4:        https://github.com/kcat/openal-soft/archive/%{submodule_3rdparty_OpenAL_openal_soft}.tar.gz
Source5:        https://github.com/KhronosGroup/OpenXR-SDK/archive/%{submodule_3rdparty_OpenXR_OpenXR_SDK}.tar.gz
Source6:        https://github.com/RPCS3/soundtouch/archive/%{submodule_3rdparty_SoundTouch_soundtouch}.tar.gz
Source7:        https://github.com/asmjit/asmjit/archive/%{submodule_3rdparty_asmjit_asmjit}.tar.gz
Source8:        https://github.com/mozilla/cubeb/archive/%{submodule_3rdparty_cubeb_cubeb}.tar.gz
Source9:        https://github.com/curl/curl/archive/%{submodule_3rdparty_curl_curl}.tar.gz
Source10:       https://github.com/Vestrel/discord-rpc/archive/%{submodule_3rdparty_discord_rpc_discord_rpc}.tar.gz
Source11:       https://github.com/FeralInteractive/gamemode/archive/%{submodule_3rdparty_feralinteractive_feralinteractive}.tar.gz
Source12:       https://github.com/RPCS3/ffmpeg-core/archive/%{submodule_3rdparty_ffmpeg}.tar.gz
Source13:       https://github.com/xioTechnologies/Fusion/archive/%{submodule_3rdparty_fusion_fusion}.tar.gz
Source14:       https://github.com/KhronosGroup/glslang/archive/%{submodule_3rdparty_glslang_glslang}.tar.gz
Source15:       https://github.com/libusb/hidapi/archive/%{submodule_3rdparty_hidapi_hidapi}.tar.gz
Source16:       https://github.com/glennrp/libpng/archive/%{submodule_3rdparty_libpng_libpng}.tar.gz
Source17:       https://github.com/libsdl-org/SDL/archive/%{submodule_3rdparty_libsdl_org_SDL}.tar.gz
Source18:       https://github.com/libusb/libusb/archive/%{submodule_3rdparty_libusb_libusb}.tar.gz
Source19:       https://github.com/llvm/llvm-project/archive/%{submodule_3rdparty_llvm_llvm}.tar.gz
Source20:       https://github.com/miniupnp/miniupnp/archive/%{submodule_3rdparty_miniupnp_miniupnp}.tar.gz
Source21:       https://github.com/protocolbuffers/protobuf/archive/%{submodule_3rdparty_protobuf_protobuf}.tar.gz
Source22:       https://github.com/zeux/pugixml/archive/%{submodule_3rdparty_pugixml}.tar.gz
Source23:       https://github.com/thestk/rtmidi/archive/%{submodule_3rdparty_rtmidi_rtmidi}.tar.gz
Source24:       https://github.com/nothings/stb/archive/%{submodule_3rdparty_stblib_stb}.tar.gz
Source25:       https://github.com/wolfSSL/wolfssl/archive/%{submodule_3rdparty_wolfssl_wolfssl}.tar.gz
Source26:       https://github.com/RPCS3/yaml-cpp/archive/%{submodule_3rdparty_yaml_cpp_yaml_cpp}.tar.gz
Source27:       https://github.com/madler/zlib/archive/%{submodule_3rdparty_zlib_zlib}.tar.gz
Source28:       https://github.com/facebook/zstd/archive/%{submodule_3rdparty_zstd_zstd}.tar.gz
BuildRequires:  anda-srpm-macros
# Looking at the CMakeLists.txt, this is the intended compiler and there are no fixes for GCC on aarch64
BuildRequires:  clang%{?llvm_major}
BuildRequires:  cmake
BuildRequires:  doxygen
BuildRequires:  git-core
BuildRequires:  glew
BuildRequires:  jack-audio-connection-kit-devel
BuildRequires:  llvm%{?llvm_major}-devel
BuildRequires:  lld%{?llvm_major}
BuildRequires:  openal-soft
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  vulkan-devel
BuildRequires:  vulkan-validation-layers
BuildRequires:  cmake(FAudio)
BuildRequires:  cmake(OpenAL)
BuildRequires:  cmake(OpenCV)
BuildRequires:  cmake(Qt6Multimedia)
BuildRequires:  cmake(Qt6Svg)
BuildRequires:  pkgconfig(sdl3)
BuildRequires:  pkgconfig(sndio)
BuildRequires:  pkgconfig(jack)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(glew)
BuildRequires:  pkgconfig(flatbuffers)
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(libusb-1.0)
BuildRequires:  pkgconfig(libevdev)
BuildRequires:  pkgconfig(libudev)
BuildRequires:  pkgconfig(gl)
BuildRequires:  pkgconfig(vulkan)
BuildRequires:  pkgconfig(libffi)
BuildRequires:  pkgconfig(libcurl)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(alsa)
BuildRequires:  pkgconfig(pugixml)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(zlib)
BuildRequires:  pkgconfig(sdl2)
BuildRequires:  pkgconfig(libavcodec)
BuildRequires:  pkgconfig(libavformat)
BuildRequires:  pkgconfig(libavutil)
BuildRequires:  pkgconfig(libswscale)
BuildRequires:  pkgconfig(libswresample)
BuildRequires:  pkgconfig(wayland-server)
BuildRequires:  pkgconfig(wayland-cursor)
BuildRequires:  pkgconfig(xkbcommon-x11)
#BuildRequires:  pkgconfig(wayland-eglstream)
Packager:       Gilver E. <roachy@fyralabs.com>

%description
%summary.

%prep
%autosetup -N -n %{name}-%{commit}

%submodule_setup 3rdparty/7zip/7zip
%submodule_setup 3rdparty/FAudio
%submodule_setup 3rdparty/GPUOpen/VulkanMemoryAllocator
%submodule_setup 3rdparty/OpenAL/openal-soft
%submodule_setup 3rdparty/OpenXR/OpenXR-SDK
%submodule_setup 3rdparty/SoundTouch/soundtouch
%submodule_setup 3rdparty/asmjit/asmjit
%submodule_setup 3rdparty/cubeb/cubeb
%submodule_setup 3rdparty/curl/curl
%submodule_setup 3rdparty/discord-rpc/discord-rpc
%submodule_setup 3rdparty/feralinteractive/feralinteractive
%submodule_setup 3rdparty/ffmpeg
%submodule_setup 3rdparty/fusion/fusion
%submodule_setup 3rdparty/glslang/glslang
%submodule_setup 3rdparty/hidapi/hidapi
%submodule_setup 3rdparty/libpng/libpng
%submodule_setup 3rdparty/libsdl-org/SDL
%submodule_setup 3rdparty/libusb/libusb
%submodule_setup 3rdparty/llvm/llvm
%submodule_setup 3rdparty/miniupnp/miniupnp
%submodule_setup 3rdparty/protobuf/protobuf
%submodule_setup 3rdparty/pugixml
%submodule_setup 3rdparty/rtmidi/rtmidi
%submodule_setup 3rdparty/stblib/stb
%submodule_setup 3rdparty/wolfssl/wolfssl
%submodule_setup 3rdparty/yaml-cpp/yaml-cpp
%submodule_setup 3rdparty/zlib/zlib
%submodule_setup 3rdparty/zstd/zstd

%conf
%if %{defined llvm_major}
export LLVM_DIR=%{_libdir}/llvm%{?llvm_major}/%{_lib}/cmake
%endif
%cmake -DDISABLE_LTO=TRUE                                                            \
    -DZSTD_BUILD_STATIC=ON                                                           \
    -DCMAKE_SKIP_RPATH=ON                                                            \
    -DBUILD_SHARED_LIBS:BOOL=OFF                                                     \
    -DUSE_NATIVE_INSTRUCTIONS=OFF                                                    \
    -DSTATIC_LINK_LLVM=OFF                                                           \
    -DUSE_SYSTEM_FAUDIO=ON                                                           \
    -DUSE_SDL=ON                                                                     \
    -DUSE_SYSTEM_SDL=ON                                                              \
    -DBUILD_LLVM=OFF                                                                 \
    -DUSE_PRECOMPILED_HEADERS=OFF                                                    \
    -DUSE_DISCORD_RPC=ON                                                             \
    -DUSE_SYSTEM_FFMPEG=ON                                                           \
    -DUSE_SYSTEM_LIBPNG=ON                                                           \
    -DUSE_SYSTEM_ZLIB=ON                                                             \
    -DUSE_SYSTEM_OPENCV=ON                                                           \
    -DUSE_SYSTEM_CURL=ON                                                             \
    -DUSE_SYSTEM_PUGIXML=OFF                                                         \
    -DUSE_SYSTEM_WOLFSSL=OFF                                                         \
    -DCMAKE_LINKER=lld%{?llvm_major:-%{llvm_major}}                                  \
    -DCMAKE_SHARED_LINKER_FLAGS="$LDFLAGS -fuse-ld=lld%{?llvm_major:-%{llvm_major}}" \
    -DCMAKE_EXE_LINKER_FLAGS="$LDFLAGS -fuse-ld=lld%{?llvm_major:-%{llvm_major}}"

%build
%cmake_build

%install
%cmake_install

%files
%doc README.md
%license LICENSE
%{_bindir}/%{name}
%{_appsdir}/%{name}.desktop
%{_metainfodir}/%{name}.metainfo.xml
%{_datadir}/%{name}/
%{_hicolordir}/48x48/apps/%{name}.png
%{_hicolordir}/scalable/apps/%{name}.svg

%changelog
* Mon Nov 30 2026 Gilver E. <roachy@fyralabs.com> - 0.0.43^20680-1
- Updated for LLVM 23
- Updated build to bundle submodule dependencies into source RPM
- Updated source license for submodule dependencies
- Swapped to the RPCS3 homepage for the URL field
* Mon Jul 20 2026 Gilver E. <roachy@fyralabs.com> - 0.0.41^19600
- Updated build for libxkbcommon-x11 dependency
- Added packager
