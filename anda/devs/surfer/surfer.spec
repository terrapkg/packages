%global appid com.gitlab.surferproject.surfer
%global submodule_f128                e60de395f0d6454c1dc546b87f06a6358425b6b6
%global submodule_instruction_decoder 02bdcbfd5663a72e4a0b1b9d54519412d417fab1

Name:           surfer
Version:        0.7.0
Release:        1%{?dist}
Summary:        Waveform viewer with a focus on a snappy, usable interface and extensibility

SourceLicense:  EUPL-1.2 AND MIT
License:        (%{sourcelicense}) AND Apache-2.0 WITH LLVM-exception AND (ISC AND (Apache-2.0 OR ISC)) AND (BSD-3-Clause OR MIT OR Apache-2.0) AND (Apache-2.0 OR ISC OR MIT) AND Apache-2.0 AND MIT AND (MIT OR Apache-2.0 OR Zlib) AND ((MIT OR Apache-2.0) AND OFL-1.1 AND Ubuntu-font-1.0) AND (0BSD OR MIT OR Apache-2.0) AND CDLA-Permissive-2.0 AND Zlib AND (ISC AND (Apache-2.0 OR ISC) AND Apache-2.0 AND MIT AND BSD-3-Clause AND (Apache-2.0 OR ISC OR MIT) AND (Apache-2.0 OR ISC OR MIT-0)) AND MIT AND (Apache-2.0 OR GPL-2.0-only) AND ((MIT OR Apache-2.0) AND Unicode-3.0) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND Apache-2.0 AND MPL-2.0 AND Unicode-3.0 AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND CC0-1.0 AND (BSD-3-Clause OR Apache-2.0) AND (Apache-2.0 OR BSL-1.0 OR MIT) AND BSL-1.0 AND ISC AND EUPL-1.2 AND ((Apache-2.0 OR MIT) AND BSD-3-Clause) AND 0BSD AND BSD-3-Clause AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (Unlicense OR MIT)
URL:            https://surfer-project.org
Source0:        https://gitlab.com/surfer-project/surfer/-/archive/v%{version}/surfer-v%{version}.tar.gz
Source1:        https://github.com/jkarns275/f128/archive/%{submodule_f128}.tar.gz
Source2:        https://github.com/ics-jku/instruction-decoder/archive/%{submodule_instruction_decoder}.tar.gz

BuildSystem:    terra_cargo
BuildRequires:  cargo-rpm-macros
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  cmake
BuildRequires:  appstream
BuildRequires:  desktop-file-utils
BuildRequires:  terra-appstream-rpm-macros
BuildRequires:  terra-cargo-rpm-macros
BuildRequires:  terra-desktop-file-rpm-macros

Packager:       Cypress Reed <cypress@fyralabs.com>

%description
A waveform viewer with a focus on a snappy usable interface and extensibility.
Supports VCD, FST and GHW files, and advanced features like automatic
instruction decoding, saving and loading wave files, mouse and keyboard
gesture control, scripting, and much more.

%package -n surver
Summary:        Server for the Surfer waveform viewer

%description -n surver
Surver serves waveform files over HTTP so a Surfer instance on another
machine can view them, without copying the files over.

%prep
%autosetup -C
%submodule_setup f128
%submodule_setup instruction-decoder
%cargo_prep_online

# %%cargo_build_crate can't detect binaries in a virtual workspace
%build
%cargo_build
%cargo_license_summary_online
%{cargo_license_online} > LICENSE.dependencies

%install -a
rm %{buildroot}%{_libdir}/liblibsurfer.so
%desktop_file_install -k Icon,Exec -v %{appid},surfer -u %F surfer/assets/%{appid}.desktop
%terra_appstream -o surfer/assets/%{appid}.metainfo.xml
install -Dm644 surfer/assets/%{appid}.png %{buildroot}%{_hicolordir}/256x256/apps/%{appid}.png

%check -a
%desktop_file_validate %{buildroot}%{_appsdir}/%{appid}.desktop

%files
%doc README.md CHANGELOG.md
%license LICENSE-EUPL-1.2.txt instruction-decoder/LICENSE LICENSE.dependencies
%{_bindir}/surfer
%{_appsdir}/%{appid}.desktop
%{_metainfodir}/%{appid}.metainfo.xml
%{_hicolordir}/256x256/apps/%{appid}.png

%files -n surver
%license LICENSE-EUPL-1.2.txt instruction-decoder/LICENSE LICENSE.dependencies
%{_bindir}/surver

%changelog
* Thu Dec 17 2026 Cypress Reed <cypress@fyralabs.com> - 0.7.0-1
- Initial package
