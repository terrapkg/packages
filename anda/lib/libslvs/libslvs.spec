%global commit 4d8704523e4bf212fadf5189f92484244f670fea
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global commit_date 20181016

Name:           libslvs
Version:        0^%{commit_date}git.%{shortcommit}
Release:        1%{?dist}
Summary:        insolated version of the constraint solver from SolveSpace: libslvs
License:        GPL-3.0-or-later
URL:            https://github.com/JacobStoren/SolveSpaceLib
Source0:        %{url}/archive/%{commit}.tar.gz
# Replaces the upstream SolveSpaceLib CMakeLists, which builds a demo executable and
# has no install rules. From https://github.com/Unlayered3D/Unlayered-Slicer/blob/main/deps/SLVS/CMakeLists.txt.in.
Source1:        CMakeLists.txt

BuildSystem:    cmake
BuildOption:    -DBUILD_SHARED_LIBS=ON
BuildRequires:  gcc-c++
BuildRequires:  cmake
Provides:       slvs = %{evr}

Packager:       Owen Zimmerman <owen@fyralabs.com>

%description
An insolated version of the geometric constraint solver from SolveSpace: libslvs

See http://solvespace.com and https://github.com/solvespace/solvespace

The original library code is not independent of the complete SolveSpace cad
application, which is somewhat inconvenient if all you need is the constraint solver.

%package devel
%pkg_devel_files

%prep -a
cp -p %{SOURCE1} CMakeLists.txt
# Fix library sonames, but keep upstream CMakeLists.txt intact
sed -i '/POSITION_INDEPENDENT_CODE ON)/a set_target_properties(slvs PROPERTIES VERSION 3.0 SOVERSION 3)' CMakeLists.txt

%files
%license LICENSE
%doc README.md
%{_libdir}/libslvs.so.3
%{_libdir}/libslvs.so.3.0

%changelog
* Thu Dec 17 2026 Owen Zimmerman <owen@fyralabs.com>
- Initial package
