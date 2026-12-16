%global pypi_name python-pptx
%global pkg_name pptx
%global _desc Create Open XML PowerPoint documents in Python.

Name:			python-%{pkg_name}
Version:		1.0.2
Release:		1%{?dist}
Summary:		Create Open XML PowerPoint documents in Python
License:		MIT
URL:			https://github.com/scanny/python-pptx
Source0:		%{pypi_source python_pptx}
BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  python3-pip
BuildRequires:  python3-setuptools

Packager:	    Owen Zimmerman <owen@fyralabs.com>

%description
%_desc

%package -n     python3-%{pkg_name}
Summary:        %{summary}
%{?python_provide:%python_provide python3-%{pkg_name}}

%description -n python3-%{pkg_name}
%_desc

%prep
%autosetup -C

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files %{pkg_name}

%files -n python3-%{pkg_name} -f %{pyproject_files}
%doc README.rst
%license LICENSE

%changelog
* Tue Dec 15 2026 Owen Zimmerman <owen@fyralabs.com> - 1.0.2-1
- Initial commit
