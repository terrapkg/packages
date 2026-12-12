%global pypi_name unrardll
%global _desc Python wrapper for the UnRAR DLL.

Name:			python-%{pypi_name}
Version:		0.1.7
Release:		1%{?dist}
Summary:		Python wrapper for the UnRAR DLL
License:		BSD-3-Clause
URL:			https://github.com/kovidgoyal/unrardll
Source0:		%{pypi_source}

BuildRequires:  python3-devel
BuildRequires:  python3-pip
BuildRequires:  python3-setuptools
BuildRequires:  gcc-c++
BuildRequires:  libunrar-devel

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
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files %{pypi_name}

%files -n python3-%{pypi_name} -f %{pyproject_files}
%doc README.rst
%license LICENSE

%changelog
* Fri Dec 11 2026 Owen Zimmerman <owen@fyralabs.com> - 0.1.7-1
- Initial commit
