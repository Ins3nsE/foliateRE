Name:           folium
Version:        4.0.1
Release:        1%{?dist}
Summary:        Read e-books in style (Folium fork)

License:        GPL-3.0-or-later AND MIT AND BSD-3-Clause AND Apache-2.0
URL:            https://github.com/Ins3nsE/foliateRE
Source0:        %{name}-%{version}.tar.gz

BuildArch:      noarch

BuildRequires:  meson >= 0.59.0
BuildRequires:  ninja-build
BuildRequires:  gettext
BuildRequires:  glib2-devel
BuildRequires:  gjs-devel >= 1.82
BuildRequires:  desktop-file-utils
BuildRequires:  appstream

Requires:       gjs >= 1.82
Requires:       gtk4 >= 4.12
Requires:       libadwaita >= 1.8
Requires:       webkitgtk6.0 >= 2.40.1
Requires:       hicolor-icon-theme

%description
Folium is a fork of Foliate, a modern e-book reader tailored for GNOME.
Supports EPUB, MOBI, KF8, FB2, CBZ, and more.

%prep
%autosetup

%build
%meson -Dcheck_runtime_deps=false
%meson_build

%install
%meson_install
%find_lang com.github.fornaxdev.Folium

%check
%meson_test

%files -f com.github.fornaxdev.Folium.lang
%license COPYING
%doc README.md
%{_bindir}/folium
%{_datadir}/com.github.fornaxdev.Folium/
%{_datadir}/applications/com.github.fornaxdev.Folium.desktop
%{_datadir}/metainfo/com.github.fornaxdev.Folium.metainfo.xml
%{_datadir}/glib-2.0/schemas/com.github.fornaxdev.Folium.gschema.xml
%{_datadir}/icons/hicolor/scalable/apps/com.github.fornaxdev.Folium.svg
%{_datadir}/icons/hicolor/symbolic/apps/com.github.fornaxdev.Folium-symbolic.svg

%changelog
* Wed Nov 25 2026 Chakalov Vladimir <vladimirchakalov@gmail.com> - 4.0.1-1
- Initial Folium 4.0.1 package
