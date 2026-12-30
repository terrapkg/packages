# The original is dead and has vulnerabilities due to it, this fork is maintained
%global npm_name @lizenz/checker
# Disabled for now. Requires Biome.
%bcond test 0

Name:          nodejs-license-checker
Version:       1.0.0
Release:       1%{?dist}
%if %{defined fedora} && 0%{?fedora} <= 46
Epoch:         1
%endif
Summary:       Collects license information from a project's installed dependency tree
SourceLicense: BSD-3-Clause
License:       Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND CC0-1.0 AND CC-BY-3.0 AND ISC AND (MIT AND CC-BY-3.0) AND MIT
URL:           https://github.com/lizenz-tooling/checker
BuildRequires: anda-srpm-macros >= 0.2.25
BuildRequires: nodejs-devel
BuildRequires: nodejs-npm
BuildRequires: nodejs-packaging
ExclusiveArch: %{nodejs_arches} noarch
BuildArch:     noarch
Packager:      Gilver E. <roachy@fyralabs.com>

%description
%{summary}.
Useful for verifying against a list of licenses that you want to allow / disallow in your project.

%prep
%npm_prep
%if %{with test}
%fetch_node_tests /test biome.json tsconfig.json
%endif

%build

%install
# I have to update these for certain Node modules AGAIN
%dnl %npm_install -s license-checker

# Bootstrap the license fetching
# Environment variable is one set during execution of %%npm_install
./dist/cli.js --limitAttributes licenses --out LICENSE.modules

%{__mkdir_p} %{buildroot}%{nodejs_sitelib}/%{npm_name}
%{__mkdir_p} %{buildroot}%{_bindir}
%{__cp} -r ./* -t %{buildroot}%{nodejs_sitelib}/%{npm_name}
%{__ln_s}f %{nodejs_sitelib}/%{npm_name}/dist/cli.js %{buildroot}%{_bindir}/license-checker

%if %{with test}
%check
%npm_audit
%npm_test
%endif

%files
%license LICENSE
%license LICENSE.modules
%doc CHANGELOG.md
%doc README.md
%doc SECURITY.md
%{_bindir}/license-checker
%{nodejs_sitelib}/%{npm_name}
