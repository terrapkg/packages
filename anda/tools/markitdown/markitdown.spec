%global pypi_name markitdown
%global _desc %{expand:
MarkItDown is a lightweight Python utility for converting
various files to Markdown for use with LLMs and related text
analysis pipelines. To this end, it is most comparable to textract,
but with a focus on preserving important document structure and
content as Markdown (including: headings, lists, tables, links, etc.)
While the output is often reasonably presentable and human-friendly,
it is meant to be consumed by text analysis tools -- and may not be
the best option for high-fidelity document conversions for human consumption.
}

Name:			python-%{pypi_name}
Version:		0.1.10
Release:		2%{?dist}
Summary:		Python tool for converting files to Markdown
License:		MIT
URL:			https://github.com/microsoft/markitdown
Source0:		%{url}/archive/refs/tags/v%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  python3-build
BuildRequires:  python3-installer
BuildRequires:  python3-wheel
BuildRequires:  python3-setuptools
BuildRequires:  python3-setuptools_scm
BuildRequires:  python3-pip
BuildRequires:  python3-devel
BuildRequires:  python3-hatchling

Packager:	    Its-J <jonah@fyralabs.com>

%description
%_desc

%package -n     python3-%{pypi_name}
Summary:        %{summary}
Recommends:     python3-%{pypi_name}+pdf = %{evr}
Recommends:     python3-%{pypi_name}+docx = %{evr}
Recommends:     python3-%{pypi_name}+pptx = %{evr}
Recommends:     python3-%{pypi_name}+xlsx = %{evr}
Recommends:     python3-%{pypi_name}+xls = %{evr}
Recommends:     python3-%{pypi_name}+outlook = %{evr}
%{?python_provide:%python_provide python3-%{pypi_name}}

%description -n python3-%{pypi_name}
%_desc

%package -n python3-%{pypi_name}-mcp
Summary:    Lightweight STDIO, Streamable HTTP, and SSE MCP server for calling MarkItDown
Requires:   python3-%{pypi_name} = %{evr}

%description -n python3-%{pypi_name}-mcp
%{summary}.

%package -n python3-%{pypi_name}-ocr
Summary:    LLM Vision plugin for MarkItDown that extracts text from images embedded in PDF, DOCX, PPTX, and XLSX files
Requires:   python3-%{pypi_name} = %{evr}

%description -n python3-%{pypi_name}-ocr
%{summary}.

%package -n python3-%{pypi_name}-sample-plugin
Summary:    Shows how to create a sample plugin for MarkItDown
Requires:   python3-%{pypi_name} = %{evr}

%description -n python3-%{pypi_name}-sample-plugin
%{summary}.

%prep
%autosetup -n markitdown-%{version}
sed -i 's/<3\.15/<3.16/' packages/markitdown/pyproject.toml
%pyproject_patch_dependency certifi:drop_constraints
%pyproject_patch_dependency markitdown:ignore
%pyproject_patch_dependency striprtf:drop_constraints
%pyproject_patch_dependency mcp:drop_constraints

%build
%pyproject_wheel -d packages/%{pypi_name}
%pyproject_wheel -d packages/%{pypi_name}-mcp
%pyproject_wheel -d packages/%{pypi_name}-ocr
%pyproject_wheel -d packages/%{pypi_name}-sample-plugin

%install
%pyproject_install
%pyproject_save_files -D %{pypi_name} %{pypi_name}
%pyproject_save_files -D %{pypi_name}-mcp %{pypi_name}_mcp
%pyproject_save_files -D %{pypi_name}-ocr %{pypi_name}_ocr
%pyproject_save_files -D %{pypi_name}-sample-plugin %{pypi_name}_sample_plugin

%files -n python3-%{pypi_name} -f %{pyproject_files -D %{pypi_name}}
%license LICENSE
%doc packages/%{pypi_name}/README.md
%{_bindir}/%{pypi_name}

%files -n python3-%{pypi_name}-mcp -f %{pyproject_files -D %{pypi_name}-mcp}
%doc packages/%{pypi_name}-mcp/README.md
%{_bindir}/%{pypi_name}-mcp

%files -n python3-%{pypi_name}-ocr -f %{pyproject_files -D %{pypi_name}-ocr}
%doc packages/%{pypi_name}-ocr/README.md

%files -n python3-%{pypi_name}-sample-plugin -f %{pyproject_files -D %{pypi_name}-sample-plugin}
%doc packages/%{pypi_name}-sample-plugin/README.md

%pyproject_extras_subpkg -n python3-%{pypi_name} -D %{pypi_name} pdf docx pptx xlsx xls outlook

%changelog
* Tue Dec 15 2026 Owen Zimmerman <owen@fyralabs.com> - 0.1.10-2
- Fix auto-generated python dependencies
- Add subpackages
- Python packaging spec updates

* Sun Jun 28 2026 Its-J <jonah@fyralabs.com> - 0.1.6-1
- Initial commit
