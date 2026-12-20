%global pypi_name pdfplumber
%global _desc Plumb a PDF for detailed information about each char, rectangle, line, et cetera — and easily extract text and tables.

Name:			python-%{pypi_name}
Version:		0.11.11
Release:		1%{?dist}
Summary:		Plumb a PDF for detailed information
License:		MIT
URL:			https://github.com/jsvine/pdfplumber
Source0:		%{pypi_source}
BuildArch:      noarch

BuildRequires:  python3-setuptools
BuildRequires:  python3-pip
BuildRequires:  python3-devel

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
%pyproject_patch_dependency pillow:drop_constraints
%pyproject_patch_dependency pypdfium2:drop_constraints

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files %{pypi_name}

%files -n python3-%{pypi_name} -f %{pyproject_files}
%doc README.md
%license LICENSE.txt
%{_bindir}/pdfplumber

%changelog
* Tue Dec 15 2026 Owen Zimmerman <owen@fyralabs.com> - 0.11.11-1
- Initial commit
