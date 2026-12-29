%define __brp_mangle_shebangs %{nil}
%global ggml_ver 1.1.0
%global __provides_exclude_from ^%{_prefix}/lib/Handy/.*$
%global __requires_exclude ^lib(transcribe|ggml.*)\.so.*$

%global appid com.pais.handy

Name:           handy
Version:        0.10.3
Release:        1%{?dist}
Summary:        A free, open source, and extensible speech-to-text application that works completely offline
SourceLicense:  MIT
License:        %{sourcelicense} AND (BSD-3-Clause OR MIT OR Apache-2.0) AND (Apache-2.0 OR ISC OR MIT) AND Apache-2.0 AND MIT AND (0BSD OR Apache-2.0) AND (Apache-2.0 OR BSL-1.0) AND (MIT OR Apache-2.0 OR Zlib) AND (0BSD OR MIT OR Apache-2.0) AND CDLA-Permissive-2.0 AND Zlib AND MIT AND ((MIT OR Apache-2.0) AND Unicode-3.0) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND Apache-2.0 AND MPL-2.0 AND Unicode-3.0 AND (CC0-1.0 OR MIT-0 OR Apache-2.0) AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND Apache-2.0 AND ISC AND (BSD-3-Clause OR Apache-2.0) AND BSD-3-Clause AND MIT AND BSL-1.0 AND ISC AND ((Apache-2.0 OR MIT) AND BSD-3-Clause) AND BSD-3-Clause AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (Unlicense OR MIT)
URL:            https://handy.computer
Source0:        https://github.com/cjpais/Handy/archive/refs/tags/v%version.tar.gz
Source1:        handy.desktop
Source2:        %appid.metainfo.xml
Packager:       madonuko <mado@fyrlabs.com>
Provides:       bundled(ggml) = %{ggml_ver}
BuildRequires:  %tauri_buildrequires
BuildRequires:  cmake
BuildRequires:  cmake(SPIRV-Headers)
BuildRequires:  pkgconfig(gtk-layer-shell-0)
BuildRequires:  pkgconfig(alsa)
BuildRequires:  pkgconfig(vulkan)
BuildRequires:  vulkan-loader
BuildRequires:  vulkan-headers
BuildRequires:  vulkan-devel
BuildRequires:  cmake(VulkanHeaders)
BuildRequires:  glslc
BuildRequires:  terra-bun-rpm-macros
BuildRequires:  terra-desktop-files-rpm-macros
BuildRequires:  terra-tauri-rpm-macros

%description
Handy is a cross-platform desktop application that provides simple, privacy-focused speech transcription. Press a shortcut, speak, and have your words appear in any text field. This happens on your own computer without sending any information to the cloud.

%prep
%autosetup -n Handy-%{version}
%tauri_prep

%build
%tauri_cargo_license_summary
%{tauri_cargo_license} > LICENSE.dependencies
%{tauri_cargo_vendor_manifest}
%bun_build

%install
%tauri_install
install -Dm755 -t %{buildroot}%{_prefix}/lib/Handy src-tauri/transcribe-libs/*
cp -pr src-tauri/resources %{buildroot}%{_prefix}/lib/Handy/
install -Dm644 src-tauri/icons/icon.png %{buildroot}%{_hicolordir}/apps/512x512/handy.png
%desktop_file_install %{S:1}
%terra_appstream -o %{S:2}

%check
%desktop_file_validate %{buildroot}%{_appsdir}/%{name}.desktop

%files
%doc README.md
%license LICENSE
%license cargo-vendor.txt
%{_bindir}/handy
%{_prefix}/lib/Handy/
%{_appsdir}/%{name}.desktop
%{_hicolordir}/apps/512x512/handy.png
%{_metainfodir}/%{appid}.metainfo.xml

%changelog
* Fri Dec 04 2026 Cypress Reed <cypress@fyralabs.com> - 0.10.2-3
- Install Tauri resources (tray icons, sounds, VAD model)

* Sat Nov 28 2026 Cypress Reed <cypress@fyralabs.com> - 0.10.2-2
- Install bundled transcribe-cpp runtime libs

* Fri Sep 11 2026 Owen Zimmerman <owen@fyralabs.com> - 0.9.6-1
- Package desktop file and icon

* Tue Aug 18 2026 madonuko <mado@fyralabs.com> - 0.9.5-1
- Initial package
