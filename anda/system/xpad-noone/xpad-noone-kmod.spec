%global commit da247eb378287b435fa2963bfaee634bda96caac
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global commitdate 20260627
%global ver 1.0
%global modulename xpad-noone
%global debug_package %{nil}
%global buildforkernels akmod
%global _description %{expand:
This is the original upstream xpad driver from the Linux kernel with support for XBox One controllers removed. If you are running the xone driver you may have to replace the xpad kernel module with this one to retain the functionality of XBox and XBox 360 controllers.}

%global commonname xpad-noone
%global dkmsname dkms-%{modulename}

Name:          %{modulename}-kmod
Version:       %{ver}^%{commitdate}git.%{shortcommit}
Release:       8%{?dist}
License:       GPL-2.0-or-later
Summary:       xpad driver with support for XBox One controllers removed
URL:           https://github.com/Jan200101/xpad-noone
Source0:       %{url}/archive/%{commit}/%{modulename}-%{commit}.tar.gz#/%{modulename}-%{shortcommit}.tar.gz
BuildRequires: gcc
BuildRequires: kmodtool
BuildRequires: make
BuildRequires: systemd-rpm-macros
Requires:      %{modulename} = %{?epoch:%{epoch}:}%{version}
Requires:      %{modulename}-akmod-modules
Requires:      akmods
Conflicts:     dkms-%{modulename}
Packager:      Gilver E. <roachy@fyralabs.com>

Source1:        no-weak-modules.conf
%if !0%{?kernels:1}
BuildRequires:  sed
%endif

%{expand:%(kmodtool --target %{_target_cpu} --repo terrapkg.com --kmodname %{modulename} %{?buildforkernels:--%{buildforkernels}} %{?kernels:--for-kernels "%{?kernels}"} 2>/dev/null) }

%description
%{_description}

# Akmods rebuilds with kernels defined; do not rebuild or reinstall userspace packages.
%if !0%{?kernels:1}
%package -n %{commonname}
License:       GPL-2.0-or-later
Summary:       xpad driver with support for XBox One controllers removed
Provides:      %{commonname}-kmod-common = %{?epoch:%{epoch}:}%{version}
Requires:      (akmod-%{commonname} = %{?epoch:%{epoch}:}%{version} or dkms-%{commonname} = %{?epoch:%{epoch}:}%{version})
Conflicts:     xow <= 0.5
Obsoletes:     xow <= 0.5
BuildArch:     noarch
Requires:       (%{commonname}-akmod-modules = %{?epoch:%{epoch}:}%{version}-%{release} if akmod-%{modulename})

%description -n %{commonname}
%{_description}

%package -n %{commonname}-akmod-modules
Summary:      Modules for Akmods
Requires:     %{commonname}-kmod = %{?epoch:%{epoch}:}%{version}
BuildArch:    noarch

%description -n %{commonname}-akmod-modules
Akmods modules for the akmod-%{commonname} package.

%package -n %{dkmsname}
License:       GPL-2.0-or-later
Summary:       xpad driver with support for XBox One controllers removed
Requires:      %{modulename} = %{?epoch:%{epoch}:}%{version}
Requires:      dkms
Conflicts:     akmod-%{modulename}
BuildArch:     noarch
Provides:       %{modulename}-kmod = %{?epoch:%{epoch}:}%{version}-%{release}

%description -n %{dkmsname}
%{_description}
%endif

%prep
%{?kmodtool_check}

kmodtool --target %{_target_cpu} --repo terrapkg.com --kmodname %{modulename} %{?buildforkernels:--%{buildforkernels}} %{?kernels:--for-kernels "%{?kernels}"} 2>/dev/null

%autosetup -n %{modulename}-%{commit}

for kernel_version  in %{?kernel_versions} ; do
  mkdir _kmod_build_${kernel_version%%___*}
  find . -mindepth 1 -maxdepth 1 ! -name '_kmod_build_*' -exec cp -a -t _kmod_build_${kernel_version%%___*} {} +
done

%if !0%{?kernels:1}
/usr/bin/sed -nE '/^BUILT_MODULE_NAME/{s@^.+"(.+)"@\1@; s|-|_|g; p}' dkms.conf > %{commonname}.conf
%endif

%build
for kernel_version  in %{?kernel_versions} ; do
  make V=1 %{?_smp_mflags} -C ${kernel_version##*___} M=${PWD}/_kmod_build_${kernel_version%%___*} VERSION=v%{version} modules
done

%install
for kernel_version in %{?kernel_versions}; do
 mkdir -p %{buildroot}%{kmodinstdir_prefix}/${kernel_version%%___*}/%{kmodinstdir_postfix}/
 install -D -m 755 _kmod_build_${kernel_version%%___*}/%{modulename}.ko %{buildroot}%{kmodinstdir_prefix}/${kernel_version%%___*}/%{kmodinstdir_postfix}/
 chmod a+x %{buildroot}%{kmodinstdir_prefix}/${kernel_version%%___*}/%{kmodinstdir_postfix}/%{modulename}.ko
done
%{?akmod_install}

%if !0%{?kernels:1}
mkdir -p %{buildroot}%{_usrsrc}/%{modulename}-%{version}/
cp -fr ./* %{buildroot}%{_usrsrc}/%{modulename}-%{version}/

%if 0%{?fedora}
install -Dpm644 %{SOURCE1} %{buildroot}%{_sysconfdir}/dkms/%{modulename}.conf
%endif
rm -f %{buildroot}%{_usrsrc}/%{modulename}-%{version}/{LICENSE,README.md}

install -Dm644 %{commonname}.conf -t %{buildroot}%{_modulesloaddir}
%endif

%if !0%{?kernels:1}
%files -n %{commonname}
%doc README.md
%license LICENSE

%files -n %{commonname}-akmod-modules
%{_modulesloaddir}/%{commonname}.conf

%post -n %{dkmsname}
dkms add -m %{modulename} -v %{version} -q --rpm_safe_upgrade || :
dkms build -m %{modulename} -v %{version} -q || :
dkms install -m %{modulename} -v %{version} -q --force || :

%preun -n %{dkmsname}
dkms remove -m %{modulename} -v %{version} -q --all --rpm_safe_upgrade || :

%files -n %{dkmsname}
%{_usrsrc}/%{modulename}-%{version}
%if 0%{?fedora}
%{_sysconfdir}/dkms/%{modulename}.conf
%endif
%endif

%changelog
* Sat Dec 12 2026 Kyle Gospodnetich <me@kylegospodneti.ch> - 1.0^20260627git.da247eb-8
- Combined akmod and dkms packages into single build

* Sat Jun 27 2026 Jan200101 <sentrycraft123@gmail.com> - 1.0^20260627git.da247eb-4
- Update package to use updated fork

* Fri Mar 07 2025 Gilver E. <rockgrub@disroot.org>
- Initial package
