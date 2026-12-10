%global tag 3.0.0-rc.11
%global git_url https://github.com/ferronweb/ferron

%global __brp_mangle_shebangs_exclude_from ^/usr/src/.*$

%global submodule_modules_http_basicauth_phc_winner_argon2       f57e61e19229e23c4445b85494dbf7c07de721cb
%global submodule_modules_observability_otlp_opentelemetry_proto 0e66a7c05a693204fa5e9660659e224017f431c5

Name:           ferron3-fips
Version:        3.0.0~rc.11
Release:        1%{?dist}
Summary:        A fast, modern web server built for production debugging
SourceLicense:  MIT AND Apache-2.0 AND (Apache-2.0 AND CC0-1.0)
License:        (%{sourcelicense}) AND (ISC AND (Apache-2.0 OR ISC)) AND (Apache-2.0 OR ISC OR MIT) AND (Apache-2.0 OR MIT) AND (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR MIT OR Zlib) AND (0BSD OR MIT OR Apache-2.0) AND CDLA-Permissive-2.0 AND Zlib AND (ISC AND (Apache-2.0 OR ISC) AND Apache-2.0 AND MIT AND BSD-3-Clause AND (Apache-2.0 OR ISC OR MIT) AND (Apache-2.0 OR ISC OR MIT-0)) AND MIT AND ((MIT OR Apache-2.0) AND Unicode-3.0) AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND Apache-2.0 AND MPL-2.0 AND Unicode-3.0 AND (BSD-2-Clause OR Apache-2.0 OR MIT) AND CC0-1.0 AND Apache-2.0 AND ISC AND BSD-3-Clause AND MIT AND BSL-1.0 AND ISC AND ((MIT OR Apache-2.0) AND Apache-2.0) AND BSD-3-Clause AND (MIT OR Apache-2.0 OR LGPL-2.1-or-later) AND (Unlicense OR MIT)
URL:            https://ferron.sh
Source0:        https://github.com/ferronweb/ferron/archive/refs/tags/%{tag}.tar.gz
Source1:        ferron.sysusers
Source2:        https://github.com/P-H-C/phc-winner-argon2/archive/%{submodule_modules_http_basicauth_phc_winner_argon2}.tar.gz
Source3:        https://github.com/open-telemetry/opentelemetry-proto/archive/%{submodule_modules_observability_otlp_opentelemetry_proto}.tar.gz

BuildRequires:  cmake
BuildRequires:  clang
BuildRequires:  perl-devel
BuildRequires:  cargo-rpm-macros
BuildRequires:  anda-srpm-macros
BuildRequires:  systemd-rpm-macros
BuildRequires:  golang

Requires:       ca-certificates
Provides:       webserver

Conflicts:      ferron
Conflicts:      ferron3

Packager:       Cypress Reed <cypress@fyralabs.com>

%description
Ferron is a fast, modern web server built for production debugging.
This build uses the FIPS 140-3 validated AWS-LC module.

%prep
%autosetup -C
%submodule_setup modules/http-basicauth/phc-winner-argon2
%submodule_setup modules/observability-otlp/opentelemetry-proto
%cargo_prep_online

%build
%cargo_build -f fips -- --config "profile.rpm.package.aws-lc-fips-sys.debug=0"
%cargo_license_summary_online
%{cargo_license_online} > LICENSE.dependencies

%install
%terra_cargo_install
install -Dm0644 configs/ferron.pkgunix.conf %{buildroot}%{_sysconfdir}/ferron/ferron.conf
install -Dm0644 %{SOURCE1} %{buildroot}%{_sysusersdir}/ferron.conf
install -Dm0644 packaging/rpm/ferron.service %{buildroot}%{_unitdir}/ferron.service
sed -i 's|/usr/sbin/ferron|%{_bindir}/ferron|' %{buildroot}%{_unitdir}/ferron.service
install -dm0755 %{buildroot}%{_localstatedir}/www/ferron
cp -r wwwroot/. %{buildroot}%{_localstatedir}/www/ferron/
install -dm0755 %{buildroot}%{_sharedstatedir}/ferron
install -dm0755 %{buildroot}%{_localstatedir}/log/ferron

%post
%systemd_post ferron.service

%preun
%systemd_preun ferron.service

%postun
%systemd_postun_with_restart ferron.service

%files
%license LICENSE LICENSE.dependencies
%doc README.md SECURITY.md CHANGELOG.md CODE_OF_CONDUCT.md CONTRIBUTING.md docs/
%{_bindir}/ferron
%{_bindir}/ferron-fmt
%{_bindir}/ferron-kdl2ferron
%{_bindir}/ferron-passwd
%{_bindir}/ferron-precompress
%{_bindir}/ferron-serve
%dir %{_sysconfdir}/ferron
%config(noreplace) %{_sysconfdir}/ferron/ferron.conf
%{_sysusersdir}/ferron.conf
%{_unitdir}/ferron.service
%dir %{_localstatedir}/www/ferron
%config(noreplace) %{_localstatedir}/www/ferron/*
%dir %attr(0755, ferron, ferron) %{_sharedstatedir}/ferron
%dir %attr(0755, ferron, ferron) %{_localstatedir}/log/ferron

%changelog
* Thu Dec 10 2026 Cypress Reed <cypress@fyralabs.com>
- Initial package
