Name:           pbpctrl
Version:        0.1.9
Release:        1%{?dist}
Summary:        Command-line utility for controlling Google Pixel Buds Pro

SourceLicense:  MIT OR Apache-2.0
License:        (0BSD OR MIT OR Apache-2.0) AND Apache-2.0 AND (Apache-2.0 OR MIT) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND BSD-2-Clause AND (BSD-3-Clause OR MIT OR Apache-2.0) AND MIT AND (MIT OR Apache-2.0) AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (MIT OR Zlib OR Apache-2.0) AND (Unlicense OR MIT)

URL:            https://github.com/qzed/pbpctrl
Source:         %{url}/archive/refs/tags/v%{version}.tar.gz
Packager:       madonuko <mado@fyralabs.com>

BuildRequires:  cargo-rpm-macros >= 24
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(alsa)
BuildRequires:  protobuf-compiler
BuildRequires:  protobuf-devel

%description
Command-line utility for controlling Google Pixel Buds Pro.

%prep
%autosetup -n pbpctrl-%{version}
%cargo_prep_online

%build
%{cargo_license_summary_online}
%cargo_license_online > LICENSE.dependencies
%{cargo_build} -p hpctl

%install
install -Dm755 target/rpm/hpctl -t %{buildroot}%{_bindir}

%files
%license LICENSE-APACHE LICENSE-MIT LICENSE.dependencies
%doc README.md
%{_bindir}/hpctl

%changelog
* Wed Dec 23 2026 Owen Zimmerman <owen@fyralabs.com> - 0.2.0-1
- Update to 0.2.0 (hpctl binary rename)
