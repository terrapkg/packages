%undefine __brp_mangle_shebangs
%global satm_version 1.2.0
%global kiritan_version 1.1.2

Name:           subatomic-server
Version:        1.1.7
Release:        1%{?dist}
Summary:        A modern package delivery system
SourceLicense:  AGPL-3.0-or-later
License:        (ISC AND (Apache-2.0 OR ISC)) AND (BSD-3-Clause OR MIT OR Apache-2.0) AND bzip2-1.0.6 AND (Apache-2.0 OR MIT) AND (Apache-2.0 OR BSL-1.0) AND (MIT OR Apache-2.0 OR Zlib) AND AGPL-3.0-or-later AND (0BSD OR MIT OR Apache-2.0) AND Zlib AND (ISC AND (Apache-2.0 OR ISC) AND Apache-2.0 AND MIT AND BSD-3-Clause AND (Apache-2.0 OR ISC OR MIT) AND (Apache-2.0 OR ISC OR MIT-0)) AND MIT AND (MIT OR Apache-2.0 OR BSD-1-Clause) AND ((MIT OR Apache-2.0) AND Unicode-3.0) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND Apache-2.0 AND Unicode-3.0 AND MPL-2.0+ AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND (Apache-2.0 OR BSL-1.0 OR MIT) AND MIT AND BSD-3-Clause AND ISC AND ((Apache-2.0 OR MIT) AND BSD-3-Clause) AND BSD-3-Clause AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (Unlicense OR MIT)
URL:            https://github.com/FyraLabs/subatomic
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz
Obsoletes:      subatomic < 1.1.7-1

BuildRequires:  rustup
BuildRequires:  cargo-rpm-macros
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(libzstd)

Packager:       Owen Zimmerman <owen@fyralabs.com>

%description
Subatomic is a package delivery system which supports multiple package formats.
It manages a repository of packages, handling updating, signing, and other
tasks.

%package -n     subatomic
Version:        %{satm_version}
Summary:        CLI web client for subatomic-server
Obsoletes:      subatomic-cli < 1.2.0-1

%description -n subatomic
CLI web client for subatomic-server.

%package -n kiritan
Version:        %{kiritan_version}
Summary:        Next-generation modern RPM repository metadata generator

%description -n kiritan
Next-generation modern RPM repository metadata generator

%prep
%autosetup -n subatomic-%{version}
%rustup_nightly

for crate in kiritan libsubatomic satm; do
pushd crates/$crate
%cargo_fetch
popd
done

%cargo_prep_online
%cargo_license_summary_online

%build
export ZSTD_SYS_USE_PKG_CONFIG=1
%cargo_build

for crate in kiritan satm; do
pushd crates/$crate
%cargo_build
popd
done

%install
install -Dm 755 target/rpm/subatomic    %{buildroot}%{_bindir}/subatomic
install -Dm 755 target/rpm/satm         %{buildroot}%{_bindir}/satm
install -Dm 755 target/rpm/kiritan      %{buildroot}%{_bindir}/kiritan
%{cargo_license_online} > LICENSE.dependencies
pushd crates/libsubatomic
%{cargo_license_online} > ../../LICENSE-libsubatomic.dependencies
popd
for crate in kiritan satm; do
mkdir -p license_${crate}
pushd crates/$crate
%{cargo_license_online} > ../../license_${crate}/LICENSE.dependencies
popd
done

%files
%doc README.md docs/*
%license LICENSE LICENSE.dependencies LICENSE-libsubatomic.dependencies
%{_bindir}/subatomic

%files -n subatomic
%license LICENSE license_satm/LICENSE.dependencies
%{_bindir}/satm

%files -n kiritan
%license LICENSE license_kiritan/LICENSE.dependencies
%{_bindir}/kiritan

%changelog
* Thu Sep 10 2026 Owen Zimmerman <owen@fyralabs.com> - 1.0.0-1
- Convert to rust format

* Fri Sep 30 2022 Cappy Ishihara <cappy@cappuchino.xyz> - 0.1.0.200283ccd3cf7c90b6a9be565ce6ff52bdec977e-1
- Intial release
