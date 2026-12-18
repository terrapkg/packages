%global commit  5c35cd2687f6260cfa4d5a33275b4a0d27f49aaf
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global commitdate 20261031

Name:           tree-sitter-spade
Version:        0^%{commitdate}git.%{shortcommit}
Release:        1%{?dist}
Summary:        Tree-sitter parser for Spade

License:        MIT
URL:            https://codeberg.org/spade-lang/tree-sitter-spade
Source0:        %{url}/archive/%{commit}.tar.gz

BuildSystem:    tree_sitter
BuildRequires:  libtree-sitter-devel
BuildRequires:  tree-sitter-srpm-macros
BuildRequires:  tree-sitter-cli
BuildRequires:  nodejs

Packager:       Cypress Reed <cypress@fyralabs.com>

%{tree_sitter_packages -l Spade}

%prep -a
tree-sitter init --update

%files -n lib%{name}
%license LICENSE.txt
%doc NOTES.md
%dir %{_datadir}/tree-sitter/queries/spade
%{_libdir}/libtree-sitter-spade.so.*

%files -n lib%{name}-devel
%dir %{_includedir}/tree_sitter
%{_includedir}/tree_sitter/tree-sitter-spade.h
%{_libdir}/libtree-sitter-spade.so
%{_libdir}/pkgconfig/tree-sitter-spade.pc

%changelog
* Thu Dec 17 2026 Cypress Reed <cypress@fyralabs.com>
- initial package
