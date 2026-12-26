%global debug_package %{nil}
# std-store libs cannot be stripped
%global __strip /bin/true

%global blooddir %{_libdir}/blood

%ifarch aarch64
%global bootarch arm64
%else
%global bootarch %{_arch}
%endif

Name:           blood
Version:        0.0.23
Release:        1%{?dist}
Summary:        A stupidly fast language for building anything

License:        MIT
URL:            https://blood-lang.org/
Source0:        https://github.com/anomalyco/blood/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
# upstream has no compat guarantees before 1.0, so always bootstrap from the matching release binary
Source1:        https://github.com/anomalyco/blood/releases/download/v%{version}/blood-%{version}-linux-%{bootarch}.tar.gz

BuildRequires:  clang

Requires:       clang

Packager:       Cypress Reed <cypress@fyralabs.com>

%description
Blood is a systems programming language.
It compiles to native code and WebAssembly.


%prep
%autosetup -n blood-%{version}
mkdir boot
tar -xf %{SOURCE1} -C boot


%build
export BLOOD_OFFLINE=1 BLOOD_TOOLCHAIN=local BLOOD_CACHE_DIR=%{_builddir}/blood-cache
PATH=$PWD/boot:$PATH blood build
mv drive blood
./blood build --std-store std-store


%install
mkdir -p %{buildroot}%{blooddir}
cp -pr blood std-store %{buildroot}%{blooddir}

mkdir %{buildroot}%{_bindir}
%{__ln_s} ../%{_lib}/blood/blood %{buildroot}%{_bindir}


%files
%license LICENSE THIRD-PARTY-NOTICES.md UNICODE-LICENSE.txt
%doc README.md docs releases
%{_bindir}/blood
%{blooddir}


%changelog
* Fri Dec 25 2026 Cypress Reed <cypress@fyralabs.com>
- Initial package based on COPR petersen/blood
