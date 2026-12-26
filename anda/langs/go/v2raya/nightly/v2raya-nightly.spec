%global commit  5bec4b08c620b9934ab3ede07423a6d8d1ddce25
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global ver v2.5.18
%global commit_date 20261226

%global goipath         github.com/v2rayA/v2rayA
Version:                %{ver}^%{commit_date}git.%{shortcommit}

%global golicenses      LICENSE
%global godocs          README.md

%gometa -f

%global gomodulesmode GO111MODULE=on

Name:           v2raya-nightly
Release:        1%{?dist}
Summary:        A web GUI client of Project V which supports VMess, VLESS, SS, SSR, Trojan, Tuic and Juicity protocols
License:        AGPL-3.0-only
Packager:       veuxit <erroor234@gmail.com>
URL:            %{gourl}
Source:         %{gosource}
Conflicts:      v2raya

Requires:       v2ray-geoip v2ray-domain-list-community

BuildRequires:  go go-rpm-macros go-srpm-macros anda-srpm-macros nodejs (yarnpkg-berry or yarnpkg) desktop-file-utils
BuildRequires:  systemd-rpm-macros

%description
%summary.

%gopkg

%prep
%goprep -A

%build
pushd gui
export YARN_ENABLE_HARDENED_MODE=0 YARN_ENABLE_IMMUTABLE_INSTALLS=0
yarn install && OUTPUT_DIR=$(pwd)/../service/server/router/web yarn build
popd

pushd core
%define gomodulesmode GO111MODULE=on
%define currentgoldflags -X main.Version=%{version}
%gobuild -o ../v2raya_core ./main
popd

pushd service
%define currentgoldflags -X github.com/v2rayA/v2rayA/conf.Version=%{version}
export GO_BUILDTAGS="with_gvisor"
%gobuild -o ../v2raya

%install
%gopkginstall
install -Dm 755 v2raya -t %{buildroot}/%{_bindir}
install -Dm 755 v2raya_core -t %{buildroot}/%{_bindir}
install -Dm 644 install/universal/v2raya.desktop -t %{buildroot}/%{_appsdir}/
install -Dm 644 install/universal/v2raya.service -t %{buildroot}/%{_unitdir}/
install -Dm 644 install/universal/v2raya-lite.service -t %{buildroot}/%{_userunitdir}/
install -Dm 644 install/universal/v2raya.default -t %{buildroot}/%{_sysconfdir}/default/v2raya.conf
install -Dm 644 gui/public/img/icons/android-chrome-512x512.png %{buildroot}/%{_hicolordir}/512x512/apps/v2raya.png
ln -s %{_datadir}/v2ray %{buildroot}%{_datadir}/v2raya

%check
%desktop_file_validate %{buildroot}/%{_appsdir}/v2raya.desktop

%post
%systemd_post v2raya.service

%preun
%systemd_preun v2raya.service

%postun
%systemd_postun_with_restart v2raya.service

%files
%doc README.md
%license LICENSE
%{_bindir}/v2raya
%{_bindir}/v2raya_core
%{_datadir}/v2raya
%{_unitdir}/v2raya.service
%{_userunitdir}/v2raya-lite.service
%{_sysconfdir}/default/v2raya.conf
%{_appsdir}/v2raya.desktop
%{_hicolordir}/512x512/apps/v2raya.png

%gopkgfiles

%changelog
* Sun Mar 8 2026 veuxit <erroor234@gmail.com> - 2.2.7.5^20260305git.d92dbf9-1
- Initial package release
