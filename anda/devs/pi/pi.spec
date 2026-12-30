%global debug_package %{nil}
%define npm_name @earendil-works/pi-coding-agent

Name:           pi
Version:        1.12.0
Release:        1%{?dist}
Summary:        Coding agent CLI with read, bash, edit, write tools and session management
License:        MIT
URL:            https://pi.dev
Source0:        http://registry.npmjs.org/%{npm_name}/-/pi-coding-agent-%{version}.tgz
Source1:        https://raw.githubusercontent.com/earendil-works/pi/refs/heads/main/LICENSE
ExclusiveArch:  x86_64 aarch64

BuildRequires:  nodejs-packaging
BuildRequires:  nodejs-npm
BuildRequires:  nodejs-license-checker
BuildRequires:  terra-nodejs-rpm-macros

Requires:       fd-find
Requires:       ripgrep

Packager:       June Fish <june@fyralabs.com>

%description
%summary.

%prep
%node_module_prep

%build

%install
%node_module_install -s pi
ln -sf %{nodejs_sitelib}/%{npm_name}/dist/cli.js %{buildroot}%{_bindir}/pi

%node_module_license -o LICENSE.modules
cp %{SOURCE1} LICENSE

%files
%doc README.md
%license LICENSE.modules
%license LICENSE
%{nodejs_sitelib}/%{npm_name}/
%{_bindir}/pi

%changelog
* Sat Aug 8 2026 June Fish <june@fyralabs.com> - 0.84.1-1
- Initial Package
