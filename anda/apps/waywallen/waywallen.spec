%global appid org.waywallen.waywallen

%global _summary Wallpaper Manager for Linux
%global subpkg_summary for %{_summary} (waywallen-
%global plugin_summary plugin %{subpkg_summary}

Name:           waywallen
Version:        0.7.2
Release:        1%{?dist}
License:        MIT
Summary:        %{_summary} (waywallen)
URL:            https://github.com/waywallen/waywallen
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz
Patch0:        rstd-core.patch
Patch1:        rstd-serde.patch

BuildRequires:  anda-srpm-macros
BuildRequires:  rust
BuildRequires:  lito >= 0.8.1
BuildRequires:  cargo
BuildRequires:  clang >= 22
BuildRequires:  cmake >= 3.28
BuildRequires:  ninja-build
BuildRequires:  pkgconfig(vulkan) >= 1.1
BuildRequires:  llvm
BuildRequires:  lld
BuildRequires:  pkgconfig(libavcodec)
BuildRequires:  pkgconfig(libavformat)
BuildRequires:  pkgconfig(libpulse)
BuildRequires:  pkgconfig(libswscale)
BuildRequires:  pkgconfig(libva)
BuildRequires:  pkgconfig(gbm)
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(libjxl)
BuildRequires:  pkgconfig(expat)
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  protobuf-compiler
BuildRequires:  qt6-qtbase-devel
BuildRequires:  cmake(Qt6WebSockets) >= 6.10
BuildRequires:  cmake(Qt6Protobuf) >= 6.10
BuildRequires:  cmake(Qt6LinguistTools) >= 6.10
BuildRequires:  cmake(Qt6ShaderTools) >= 6.10
BuildRequires:  qt6-qtbase-private-devel
BuildRequires:  sqlite-devel
BuildRequires:  glslang
BuildRequires:  git-lfs
BuildRequires:  llvm-devel
BuildRequires:  clang-devel
%if 0%{?fedora} >= 45
BuildRequires:  pkgconfig(lua) >= 5.5
%endif

Requires:       waywallen-display
Requires:       vulkan-loader >= 1.1
Requires:       qt6-qtgrpc >= 6.10

Recommends:     open-wallpaper-engine
Recommends:     waywallen-ui
Recommends:     waywallen-cli
Recommends:     waywallen-gltf-plugin
Recommends:     waywallen-image-plugin
Recommends:     waywallen-pixiv-plugin
Recommends:     waywallen-sketchfab-plugin
Recommends:     waywallen-video-plugin
Recommends:     waywallen-wallhaven-plugin
Recommends:     waywallen-web-helper

Packager:       L1oly <lid2011@ukr.net>

%description
Waywallen is a dynamic wallpaper solution for Linux desktops.
It started life as a Wallpaper Engine plugin for KDE.

%package devel
%pkg_devel_files
%exclude %{_libdir}/libwaywallen-bridge.so

%package bridge
Summary:         Bridge .so to enable plugin support %{subpkg_summary}bridge)
Obsoletes:       waywallen-libs < %{evr}
Provides:        waywallen-libs = %{evr}
%description bridge
%{summary}.

%package cli
Summary:         CLI %{subpkg_summary}cli)
Requires:        %{name}%{?_isa} = %{evr}
%description cli
%{summary}.

%package ui
Summary:         GUI %{subpkg_summary}ui)
Requires:        %{name}%{?_isa} = %{evr}
%description ui
%{summary}.

%package image-plugin
Summary:        Image %{plugin_summary}image-plugin)
Requires:        %{name}%{?_isa} = %{evr}
Requires:        waywallen-bridge
%description image-plugin
%{summary}.

%package video-plugin
Summary:         Video %{plugin_summary}video-plugin)
Requires:        %{name}%{?_isa} = %{evr}
Requires:        waywallen-bridge
%description video-plugin
%{summary}.

%package gltf-plugin
Summary:         glTF %{plugin_summary}gltf-plugin)
Requires:        %{name}%{?_isa} = %{evr}
Requires:        waywallen-bridge
%description gltf-plugin
%{summary}.

%package wallhaven-plugin
Summary:         Wallhaven %{plugin_summary}wallhaven-plugin)
Requires:        %{name}%{?_isa} = %{evr}
Requires:        waywallen-bridge
%description wallhaven-plugin
%{summary}.

%package pixiv-plugin
Summary:         Pixiv %{plugin_summary}pixiv-plugin)
Requires:        %{name}%{?_isa} = %{evr}
Requires:        waywallen-bridge
%description pixiv-plugin
%{summary}.

%package sketchfab-plugin
Summary:         Sketchfab %{plugin_summary}sketchfab-plugin)
Requires:        %{name}%{?_isa} = %{evr}
Requires:        waywallen-bridge
%description sketchfab-plugin
%{summary}.

%package web-helper
Summary:         Web helper %{subpkg_summary}web-helper)
Requires:        %{name}%{?_isa} = %{evr}
%description web-helper
%{summary}.

%prep
%autosetup -N
%if 0%{?fedora} >= 45
mkdir -p %{_builddir}/pkgconfig
ln -sf %{_libdir}/pkgconfig/lua.pc %{_builddir}/pkgconfig/lua5.5.pc
%endif
lito fetch --all-features
for d in "$HOME"/.local/share/lito/registry/tree/rstd-core-0.1.23-*/; do
    %patch 0 -d "$d" -p1
done
for d in "$HOME"/.local/share/lito/registry/tree/rstd-serde-0.1.23-*/; do
    %patch 1 -d "$d" -p1
done

%build
export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
export ZSTD_SYS_USE_PKG_CONFIG=1
export RUSTFLAGS="%{build_rustflags} -C link-arg=-fuse-ld=lld"
%if 0%{?fedora} >= 45
export PKG_CONFIG_PATH="%{_builddir}/pkgconfig:${PKG_CONFIG_PATH}"
lito build --locked --offline --profile release 
%else
lito build --locked --offline --profile release --features luato/vendored
%endif

%install
%if 0%{?fedora} >= 45
export PKG_CONFIG_PATH="%{_builddir}/pkgconfig:${PKG_CONFIG_PATH}"
lito install --prefix %{buildroot}%{_prefix} --profile release
%else
lito install --prefix %{buildroot}%{_prefix} --profile release --features luato/vendored
%endif
mkdir -p %{buildroot}%{_libdir}
mv %{buildroot}%{_prefix}/lib/* %{buildroot}%{_libdir}/
rmdir %{buildroot}%{_prefix}/lib

%terra_appstream

%files
%license LICENSE
%doc README.md
%{_bindir}/waywallen
%{_bindir}/waywallen-probe
%{_bindir}/waywallen-i18n
%dir %{_datadir}/waywallen
%dir %{_datadir}/waywallen/plugins

%files cli
%{_bindir}/waywallen-switch

%files ui
%{_bindir}/waywallen-ui
%{_appsdir}/%{appid}.desktop
%{_scalableiconsdir}/%{appid}.svg
%{_datadir}/metainfo/%{appid}.metainfo.xml

%files bridge
%license LICENSE
%doc README.md
%{_libdir}/libwaywallen-bridge.so

%files image-plugin
%{_bindir}/waywallen-image-renderer
%{_datadir}/waywallen/plugins/org.waywallen.image

%files video-plugin
%{_bindir}/waywallen-video-renderer
%{_datadir}/waywallen/plugins/org.waywallen.video/

%files gltf-plugin
%{_bindir}/waywallen-gltf-renderer
%{_datadir}/waywallen/plugins/org.waywallen.gltf/

%files wallhaven-plugin
%{_datadir}/waywallen/plugins/org.waywallen.wallhaven/

%files pixiv-plugin
%{_datadir}/waywallen/plugins/org.waywallen.pixiv/

%files sketchfab-plugin
%{_datadir}/waywallen/plugins/org.waywallen.sketchfab/

%files web-helper
%{_bindir}/waywallen-web-helper

%changelog
* Tue Dec 15 2026 L1oly <lid2011@ukr.net>
- Split to more packages to make gui and plugins not required
* Thu Nov 19 2026 L1oly <lid2011@ukr.net>
- Use system lua >= 5.5, remove %conf
* Thu Oct 29 2026 L1oly <lid2011@ukr.net>
- Initial commit
