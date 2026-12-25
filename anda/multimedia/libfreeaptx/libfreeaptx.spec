Name:           libfreeaptx
Version:        0.2.2
Release:        1%{?dist}
Summary:        Open Source implementation of Audio Processing Technology codec (aptX)

License:        LGPL-2.1-or-later
URL:            https://github.com/iamthehorker/libfreeaptx
Source0:        %{url}/archive/%{version}/%{name}-%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  make

Packager:       Cypress Reed <cypress@fyralabs.com>

%description
This is Open Source implementation of Audio Processing Technology codec (aptX)
derived from ffmpeg 4.0 project and licensed under LGPLv2.1+. This codec is
mainly used in Bluetooth A2DP profile.

%package        devel
%pkg_devel_files

%description    devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%package        tools
Summary:        %{name} encoder and decoder utilities
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description    tools
The %{name}-tools package contains openaptxenc encoder and openaptxdec decoder
command-line utilities.

%prep
%autosetup

%build
# Skip building static binaries
# Environment variable CFLAGS are overridden in makefile so we override that
%make_build STATIC_UTILITIES= LDFLAGS="%{build_ldflags}" CFLAGS="%{optflags}"

%install
# Skip build in install phase
%make_install PREFIX= LIBDIR="%{_libdir}" INCDIR="%{_includedir}" BINDIR="%{_bindir}"

%files
%license COPYING
%{_libdir}/%{name}.so.0
%{_libdir}/%{name}.so.%{version}

%files tools
%{_bindir}/freeaptxenc
%{_bindir}/freeaptxdec

%changelog
* Fri Dec 25 2026 Cypress Reed <cypress@fyralabs.com>
- Port to Terra from RPMFusion
