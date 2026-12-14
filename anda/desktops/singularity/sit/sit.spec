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

%pkg_completion -b

%install -a
%find_lang sit1

%files -f sit1.lang
%license COPYING
%doc README.md
%{_bindir}/sit-*
%{_libdir}/gio/modules/libgio-sitvfs.so
%{_libdir}/girepository-1.0/Sit-1.typelib
%{_libdir}/girepository-1.0/SitWayland-1.typelib
%{_libdir}/libsit-1.so.2
%{_libdir}/libsit-1.so.2.2200.4
%{_appsdir}/org.sinty.sit.Demo4.desktop
%{_appsdir}/org.sinty.sit.NodeEditor.desktop
%{_appsdir}/org.sinty.sit.PrintEditor4.desktop
%{_appsdir}/org.sinty.sit.Shaper.desktop
%{_appsdir}/org.sinty.sit.WidgetFactory4.desktop
%{_datadir}/gettext/its/sit4builder.its
%{_datadir}/gettext/its/sit4builder.loc
%{_datadir}share/glib-2.0/schemas/org.sinty.sit.Demo4.gschema.xml
%{_datadir}/glib-2.0/schemas/org.sinty.sit.Inspector.gschema.xml
%{_datadir}share/glib-2.0/schemas/org.sinty.sit.Settings.ColorChooser.gschema.xml
%{_datadir}/glib-2.0/schemas/org.sinty.sit.Settings.Debug.gschema.xml
%{_datadir}/glib-2.0/schemas/org.sinty.sit.Settings.EmojiChooser.gschema.xml
%{_datadir}/glib-2.0/schemas/org.sinty.sit.Settings.FileChooser.gschema.xml
%{_scalableiconsdir}/org.sinty.sit.Demo4.svg
%{_scalableiconsdir}/org.sinty.sit.NodeEditor.Devel.svg
%{_scalableiconsdir}apps/org.sinty.sit.NodeEditor.svg
%{_scalableiconsdir}apps/org.sinty.sit.PrintEditor4.Devel.svg
%{_scalableiconsdir}apps/org.sinty.sit.PrintEditor4.svg
%{_scalableiconsdir}/org.sinty.sit.Shaper.Devel.svg
%{_scalableiconsdir}apps/org.sinty.sit.Shaper.svg
%{_scalableiconsdir}/org.sinty.sit.WidgetFactory4.svg
%{_scalableiconsdir}/org.sinty.sit.Demo4-symbolic.svg
%{_scalableiconsdir}/org.sinty.sit.NodeEditor-symbolic.svg
%{_scalableiconsdir}/org.sinty.sit.PrintEditor4-symbolic.svg
%{_scalableiconsdir}/org.sinty.sit.Shaper-symbolic.svg
%{_scalableiconsdir}apps/org.sinty.sit.WidgetFactory4-symbolic.svg
2026-12-14T20:06:10.0593360Z [33mrpmbuild[0m │    /usr/share/metainfo/org.sinty.sit.Demo4.appdata.xml
2026-12-14T20:06:10.0593872Z [33mrpmbuild[0m │    /usr/share/metainfo/org.sinty.sit.NodeEditor.appdata.xml
2026-12-14T20:06:10.0594419Z [33mrpmbuild[0m │    /usr/share/metainfo/org.sinty.sit.PrintEditor4.appdata.xml
2026-12-14T20:06:10.0594977Z [33mrpmbuild[0m │    /usr/share/metainfo/org.sinty.sit.WidgetFactory4.appdata.xml
2026-12-14T20:06:10.0595460Z [33mrpmbuild[0m │    /usr/share/mime/packages/sit-mime.xml
2026-12-14T20:06:10.0595856Z [33mrpmbuild[0m │    /usr/share/sit-1/emoji/bn.gresource
2026-12-14T20:06:10.0596243Z [33mrpmbuild[0m │    /usr/share/sit-1/emoji/da.gresource
2026-12-14T20:06:10.0596632Z [33mrpmbuild[0m │    /usr/share/sit-1/emoji/de.gresource
2026-12-14T20:06:10.0597287Z [33mrpmbuild[0m │    /usr/share/sit-1/emoji/es.gresource
2026-12-14T20:06:10.0597670Z [33mrpmbuild[0m │    /usr/share/sit-1/emoji/et.gresource
2026-12-14T20:06:10.0598049Z [33mrpmbuild[0m │    /usr/share/sit-1/emoji/fi.gresource
2026-12-14T20:06:10.0598442Z [33mrpmbuild[0m │    /usr/share/sit-1/emoji/fr.gresource
2026-12-14T20:06:10.0598963Z [33mrpmbuild[0m │    /usr/share/sit-1/emoji/hi.gresource
2026-12-14T20:06:10.0599545Z [33mrpmbuild[0m │    /usr/share/sit-1/emoji/hu.gresource
2026-12-14T20:06:10.0599941Z [33mrpmbuild[0m │    /usr/share/sit-1/emoji/it.gresource
2026-12-14T20:06:10.0600559Z [33mrpmbuild[0m │    /usr/share/sit-1/emoji/ja.gresource
2026-12-14T20:06:10.0600951Z [33mrpmbuild[0m │    /usr/share/sit-1/emoji/ko.gresource
2026-12-14T20:06:10.0601332Z [33mrpmbuild[0m │    /usr/share/sit-1/emoji/lt.gresource
2026-12-14T20:06:10.0601713Z [33mrpmbuild[0m │    /usr/share/sit-1/emoji/ms.gresource
2026-12-14T20:06:10.0602093Z [33mrpmbuild[0m │    /usr/share/sit-1/emoji/nb.gresource
2026-12-14T20:06:10.0602485Z [33mrpmbuild[0m │    /usr/share/sit-1/emoji/nl.gresource
2026-12-14T20:06:10.0602869Z [33mrpmbuild[0m │    /usr/share/sit-1/emoji/pl.gresource
2026-12-14T20:06:10.0603249Z [33mrpmbuild[0m │    /usr/share/sit-1/emoji/pt.gresource
2026-12-14T20:06:10.0603629Z [33mrpmbuild[0m │    /usr/share/sit-1/emoji/ru.gresource
2026-12-14T20:06:10.0604019Z [33mrpmbuild[0m │    /usr/share/sit-1/emoji/sv.gresource
2026-12-14T20:06:10.0604701Z [33mrpmbuild[0m │    /usr/share/sit-1/emoji/th.gresource
2026-12-14T20:06:10.0605092Z [33mrpmbuild[0m │    /usr/share/sit-1/emoji/uk.gresource
2026-12-14T20:06:10.0605473Z [33mrpmbuild[0m │    /usr/share/sit-1/emoji/zh.gresource
2026-12-14T20:06:10.0605847Z [33mrpmbuild[0m │    /usr/share/sit-1/migrate/css.tsv
2026-12-14T20:06:10.0606212Z [33mrpmbuild[0m │    /usr/share/sit-1/migrate/env.tsv
2026-12-14T20:06:10.0606591Z [33mrpmbuild[0m │    /usr/share/sit-1/migrate/headers.tsv
2026-12-14T20:06:10.0606991Z [33mrpmbuild[0m │    /usr/share/sit-1/migrate/members.tsv
2026-12-14T20:06:10.0607380Z [33mrpmbuild[0m │    /usr/share/sit-1/migrate/names.tsv
2026-12-14T20:06:10.0607769Z [33mrpmbuild[0m │    /usr/share/sit-1/migrate/settings.txt
2026-12-14T20:06:10.0608150Z [33mrpmbuild[0m │    /usr/share/sit-1/sit4builder.rng
2026-12-14T20:06:10.0608525Z [33mrpmbuild[0m │    /usr/share/sit-1/valgrind/sit.supp

%changelog
* Thu Dec 10 2026 Owen Zimmerman <owen@fyralabs.com>
- Initial commit
