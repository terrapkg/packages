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
BuildOption:    -Dman-pages=true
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
BuildRequires:  gi-docgen
BuildRequires:  python3-docutils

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
%{_bindir}/sit-builder-tool
%{_bindir}/sit-path-tool
%{_bindir}/sit-rendernode-tool
%{_bindir}/sit-image-tool
%{_bindir}/sit-encode-symbolic-svg
%{_bindir}/sit-query-settings
%{_datadir}/gettext/its/sit4builder.its
%{_datadir}/gettext/its/sit4builder.loc
%{_datadir}/sit-1/sit4builder.rng
%{_datadir}/sit-1/valgrind/sit.supp

%package libs
%pkg_libs_files

%pkg_completion -B sit-builder-tool sit-demo sit-image-tool sit-node-editor sit-path-tool sit-print-editor sit-rendernode-tool sit-widget-factory

%install -a
%find_lang sit1

%files -f sit1.lang
%license COPYING
%doc README.md
%{_bindir}/sit-launch
%{_bindir}/sit-migrate
%{_bindir}/sit-update-icon-cache
%{_bindir}/sit-demo-application
%{_bindir}/sit-icon-editor
%{_bindir}/sit-demo
%{_bindir}/sit-node-editor
%{_bindir}/sit-print-editor
%{_bindir}/sit-render-theme-icons
%{_bindir}/sit-widget-factory
%{_mandir}/man1/sit-broadwayd.1*
%{_mandir}/man1/sit-builder-tool.1*
%{_mandir}/man1/sit-demo-application.1*
%{_mandir}/man1/sit-demo.1*
%{_mandir}/man1/sit-encode-symbolic-svg.1*
%{_mandir}/man1/sit-image-tool.1*
%{_mandir}/man1/sit-launch.1*
%{_mandir}/man1/sit-node-editor.1*
%{_mandir}/man1/sit-path-tool.1*
%{_mandir}/man1/sit-query-settings.1*
%{_mandir}/man1/sit-rendernode-tool.1*
%{_mandir}/man1/sit-update-icon-cache.1*
%{_mandir}/man1/sit-widget-factory.1*
%{_libdir}/gio/modules/libgio-sitvfs.so
%{_libdir}/girepository-1.0/Sit-1.typelib
%{_libdir}/girepository-1.0/SitWayland-1.typelib
%{_appsdir}/org.sinty.sit.Demo4.desktop
%{_appsdir}/org.sinty.sit.NodeEditor.desktop
%{_appsdir}/org.sinty.sit.PrintEditor4.desktop
%{_appsdir}/org.sinty.sit.Shaper.desktop
%{_appsdir}/org.sinty.sit.WidgetFactory4.desktop
%{_datadir}/glib-2.0/schemas/org.sinty.sit.Inspector.gschema.xml
%{_datadir}/glib-2.0/schemas/org.sinty.sit.Settings.ColorChooser.gschema.xml
%{_datadir}/glib-2.0/schemas/org.sinty.sit.Settings.Debug.gschema.xml
%{_datadir}/glib-2.0/schemas/org.sinty.sit.Settings.EmojiChooser.gschema.xml
%{_datadir}/glib-2.0/schemas/org.sinty.sit.Settings.FileChooser.gschema.xml
%{_scalableiconsdir}/org.sinty.sit.Demo4.svg
%{_scalableiconsdir}/org.sinty.sit.NodeEditor.Devel.svg
%{_scalableiconsdir}/org.sinty.sit.NodeEditor.svg
%{_scalableiconsdir}/org.sinty.sit.PrintEditor4.Devel.svg
%{_scalableiconsdir}/org.sinty.sit.PrintEditor4.svg
%{_scalableiconsdir}/org.sinty.sit.Shaper.Devel.svg
%{_scalableiconsdir}/org.sinty.sit.Shaper.svg
%{_scalableiconsdir}/org.sinty.sit.WidgetFactory4.svg
%{_hicolordir}/symbolic/apps/org.sinty.sit.Demo4-symbolic.svg
%{_hicolordir}/symbolic/apps/org.sinty.sit.NodeEditor-symbolic.svg
%{_hicolordir}/symbolic/apps/org.sinty.sit.PrintEditor4-symbolic.svg
%{_hicolordir}/symbolic/apps/org.sinty.sit.Shaper-symbolic.svg
%{_hicolordir}/symbolic/apps/org.sinty.sit.WidgetFactory4-symbolic.svg
%{_metainfodir}/org.sinty.sit.Demo4.appdata.xml
%{_metainfodir}/org.sinty.sit.NodeEditor.appdata.xml
%{_metainfodir}/org.sinty.sit.PrintEditor4.appdata.xml
%{_metainfodir}/org.sinty.sit.WidgetFactory4.appdata.xml
%{_datadir}/mime/packages/sit-mime.xml
%{_datadir}/sit-1/emoji/*.gresource
%{_datadir}/sit-1/migrate/*.tsv
%{_datadir}/sit-1/migrate/settings.txt
%{_datadir}/glib-2.0/schemas/org.sinty.sit.Demo4.gschema.xml

%changelog
* Thu Dec 10 2026 Owen Zimmerman <owen@fyralabs.com>
- Initial commit
