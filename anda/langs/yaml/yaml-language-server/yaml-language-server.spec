%define debug_package %nil
%global npm_name yaml-language-server

Name:           %npm_name
Version:        2.0.0
Release:        1%{?dist}
Summary:        YAML language server
License:        MIT AND BSD-3-Clause AND ISC
SourceLicense:  MIT
URL:            https://github.com/redhat-developer/yaml-language-server
Packager:       madonuko <mado@fyralabs.com>
BuildRequires:  terra-nodejs-rpm-macros
BuildRequires:  nodejs-license-checker

%description
Provides YAML language features over the Language Server Protocol (LSP), including validation, completion, hover, formatting, document symbols, and schema-based intelligence.

%prep
%node_module_prep

%build
%node_module_license_summary
%node_module_license -o LICENSE.modules

%install
%node_module_install

%files
%doc README.md
%license LICENSE LICENSE.modules
%nodejs_sitelib/%npm_name/
%_bindir/%npm_name

%changelog
* Tue Aug 18 2026 madonuko <mado@fyralabs.com> - 1.24.0-1
- Initial package
