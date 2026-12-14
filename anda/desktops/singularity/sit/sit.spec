%global commit 66fdcd3398bf9125f69099f564bb84e279d1696e
%global commit_date 20261210
%global shortcommit %(c=%{commit}; echo ${c:0:7})

%global _lto_cflags %{nil}

Name:           sit
Summary:        GTK 4 with the Singularity Interface Toolkit extensions
Version:        0~%{commit_date}git.%{shortcommit}
Release:        1%{?dist}
License:        LGPL-2.1-or-later
URL:            https://github.com/singularityos-lab/sit
Source0:        %{url}/archive/%{commit}/sit-%{commit}.tar.gz
BuildSystem:    meson
BuildOption:    -Dbuild-testsuite=false
BuildOption:    -Dbuild-tests=false
BuildOption:    -Dbuild-examples=false
BuildRequires:  meson
BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  vala
BuildRequires:  pkgconfig(pango)
BuildRequires:  pkgconfig(cairo-gobject)
BuildRequires:  pkgconfig(libtiff-4)
BuildRequires:  pkgconfig(epoxy)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(graphene-gobject-1.0)
BuildRequires:  pkgconfig(iso-codes)
BuildRequires:  pkgconfig(gstreamer-play-1.0)
BuildRequires:  pkgconfig(wayland-protocols)
BuildRequires:  pkgconfig(cups)
BuildRequires:  giflib-devel
BuildRequires:  glslc
BuildRequires:  foundation
BuildRequires:  gettext

Packager:       Owen Zimmerman <owen@fyralabs.com>

%description
SIT is the Singularity Interface Toolkit, the toolkit
of the Singularity desktop and its applications.
It started as a fork of GTK 4.22.4 and now has a name of its own:

    The library is libsit-1 and the pkg-config module is sit-1;
    C symbols use the sit_ prefix and types the Sit prefix,
    including the former GDK and GSK layers;
    the introspection namespace is Sit-1 and the Vala bindings are sit-1.vapi.

%package devel
%pkg_devel_files

%install -a
%find_lang sit1

%files -f sit1.lang
%license COPYING
%doc README.md

%changelog
* Thu Dec 10 2026 Owen Zimmerman <owen@fyralabs.com>
- Initial commit
