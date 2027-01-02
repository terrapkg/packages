%define debug_package %{nil}
# no matter what i did build makes no debug info
%global waywallen_plugin_summary %{summary} (waywallen plugin)

Name:           open-wallpaper-engine
Version:        0.4.3
Release:        1%{?dist}
License:        GPL-2.0-only
Summary:        Open source wallpaper engine implement mostly for linux
URL:            https://github.com/waywallen/open-wallpaper-engine
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz
Patch0:        rstd-core.patch
Patch1:        rstd-serde.patch

BuildRequires:  cmake >= 4.0
BuildRequires:  lito >= 0.3.0
BuildRequires:  clang >= 22
BuildRequires:  ninja-build
BuildRequires:  llvm-devel
BuildRequires:  pkgconfig(liblz4)
BuildRequires:  pkgconfig(glfw3)
BuildRequires:  pkgconfig(wayland-egl)
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(libavcodec)
BuildRequires:  pkgconfig(libavformat)
BuildRequires:  pkgconfig(libpulse)
BuildRequires:  pkgconfig(libswscale)
BuildRequires:  pkgconfig(libva)
BuildRequires:  pkgconfig(eigen3)
BuildRequires:  pkgconfig(glslang)
BuildRequires:  pkgconfig(openal)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  cef-devel
BuildRequires:  quickjs-ng-devel
BuildRequires:  waywallen-devel
BuildRequires:  waywallen-bridge
BuildRequires:  glslang
BuildRequires:  lld
BuildRequires:  git
BuildRequires:  clang-devel
BuildRequires:  llvm-devel

Requires:       cef

Packager:       L1oly <lid2011@ukr.net>

%description
%{summary}.

%package -n      waywallen-%{name}
Summary:         %{waywallen_plugin_summary}
Requires:        %{name}%{?_isa} = %{evr}
Requires:        waywallen
Requires:        waywallen-bridge
Requires:        waywallen-web-helper
Supplements:     (%{name} and waywallen)
%description -n  waywallen-%{name}
%{waywallen_plugin_summary}.

%prep
%autosetup -N
mkdir -p .lito
cat > .lito/config.toml <<'EOF'
[tools.cmake.overrides.Eigen3]
source = "installed"

[tools.cmake.overrides.glslang]
source = "installed"

[tools.cmake.overrides.qjs]
source = "installed"

[tools.cmake.overrides.CEF]
source = "installed"
EOF
lito fetch --all-features
for d in "$HOME"/.local/share/lito/registry/tree/rstd-core-0.1.23-*/; do
    %patch 0 -d "$d" -p1
done
for d in "$HOME"/.local/share/lito/registry/tree/rstd-serde-0.1.23-*/; do
    %patch 1 -d "$d" -p1
done

%build
OWE_WAYWALLEN_PLUGIN_BUNDLE_LAYOUT=ON
lito build --profile release --features waywallen

%install
lito install -p owe-waywallen-plugin --prefix %{buildroot}%{_prefix} --profile release
ln -sf ./weweb/owe-web %{buildroot}%{_bindir}/owe-web

%files
%license LICENSE
%doc README.md
%{_bindir}/owe-web
%{_bindir}/owe-scene
%{_bindir}/weweb
%dir %{_bindir}/weweb

%files -n waywallen-%{name}
%{_datadir}/waywallen/plugins/org.waywallen.open-wallpaper-engine

%changelog
* Sat Nov 28 2026 L1oly <lid2011@ukr.net>
- Spilt packages cuz standalone binaries where added

* Thu Oct 29 2026 L1oly <lid2011@ukr.net>
- Initial commit
