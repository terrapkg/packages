%global crate tungsay

%undefine __brp_mangle_shebangs

Name:           tungsay
Version:        0.1.1
Release:        1%{?dist}
Summary:        TungSay is a cowsay clone written in Rust.
License:        MIT 
URL:            https://crates.io/crates/tungsay
Source:         %{terra_crates_source}
BuildSystem:    terra_cargo
BuildRequires:  cargo-rpm-macros
BuildRequires:  cmake
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  cargo4rpm
Packager:       Riley Loo <dev@zackerthescar.com>

%description
%{summary}.

%files
%doc README.md
%license LICENSE LICENSE.dependencies
%{_bindir}/tungsay

%changelog
* Thu Dec 24 2026 Riley Loo <dev@zackerthescar.com > - 0.1.1-1
- Initial commit
