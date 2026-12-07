%global commit cacb543eabeb09f5a43a48cc764001294e3903b6
%global commit_date 20261113
%global shortcommit %(c=%{commit}; echo ${c:0:7})

Name:			NiriMod
Version:		0~%{commit_date}git.%{shortcommit}
Release:		2%{?dist}
Summary:		A visual, interactive configuration interface for the niri Wayland compositor
License:		MIT
URL:			https://github.com/srinivasr/NiriMod
Source0:		%{url}/archive/%{commit}/NiriMod-%{commit}.tar.gz
Source1:        NiriMod.desktop

BuildRequires:  python3-devel
BuildRequires:  python3-hatchling
BuildRequires:  python3-pip

Requires:       gtk4
Requires:       libadwaita
Requires:       hicolor-icon-theme

Enhances:       niri

Provides:       nirimod

Packager:	    Owen Zimmerman <owen@fyralabs.com>

BuildArch:      noarch

%description
%{summary}.

%prep
%autosetup -C

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files nirimod
install -Dm644 data/nirimod.svg %{buildroot}%{_scalableiconsdir}/nirimod.svg
install -Dm644 %{S:1}           %{buildroot}%{_appsdir}/nirimod.desktop

%files -f %{pyproject_files}
%doc README.md
%license LICENSE
%{_bindir}/nirimod
%{_scalableiconsdir}/nirimod.svg
%{_appsdir}/nirimod.desktop

%changelog
* Fri Dec 04 2026 Owen Zimmerman <owen@fyralabs.com>
- Initial commit
