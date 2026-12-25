%global pypi_name pypdfium2
%global _desc Python bindings to PDFium, reasonably cross-platform.

%define debug_package %{nil}

Name:			python-%{pypi_name}
Version:		5.16.0
Release:		1%{?dist}
Summary:		Python bindings to PDFium, reasonably cross-platform
License:		(Apache-2.0 OR BSD-3-Clause)
URL:			https://github.com/pypdfium2-team/pypdfium2
Source0:		%{pypi_source}

BuildRequires:  python3-setuptools
BuildRequires:  python3-pip
BuildRequires:  python3-devel
BuildRequires:  pdfium-devel

Packager:	    Owen Zimmerman <owen@fyralabs.com>

%description
%_desc

%package -n     python3-%{pypi_name}
Summary:        %{summary}
%{?python_provide:%python_provide python3-%{pypi_name}}

%description -n python3-%{pypi_name}
%_desc

%prep
%autosetup -C

%build
export PDFIUM_PLATFORM='system-search'
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -l 'pypdfium2*'

%files -n python3-%{pypi_name} -f %{pyproject_files}
%doc README.md
%license LICENSES/*
%{_bindir}/pypdfium2

%changelog
* Tue Dec 15 2026 Owen Zimmerman <owen@fyralabs.com> - 5.15.2-1
- Initial commit
