%global pypi_name cobble
%global _desc Create Python data objects.

Name:			python-%{pypi_name}
Version:		0.1.4
Release:		1%{?dist}
Summary:		Create Python data objects
License:		BSD-2-Clause
URL:			https://github.com/mwilliamson/python-cobble
Source0:		%{url}/archive/refs/tags/%{version}.tar.gz
Source1:        https://raw.githubusercontent.com/s-a/license/master/_licenses/bsd-2-clause.txt
BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-wheel
BuildRequires:  python3-setuptools
BuildRequires:  python3-pip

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
cp %{S:1} LICENSE

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files %{pypi_name}

%files -n python3-%{pypi_name} -f %{pyproject_files}
%doc README.rst
%license LICENSE

%changelog
* Tue Dec 15 2026 Owen Zimmerman <owen@fyralabs.com> - 0.1.4-1
- Initial commit
