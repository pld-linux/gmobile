#
# Conditional build:
%bcond_without	apidocs		# API documentation
%bcond_without	static_libs	# static libraries
#
Summary:	Functions useful in mobile related, GLib based projects
Summary(pl.UTF-8):	Funkcje przydatne w opartych na GLib projektach dla urządzeń przenośnych
Name:		gmobile
Version:	0.7.5
Release:	1
License:	LGPL v2.1+
Group:		Libraries
Source0:	https://sources.phosh.mobi/releases/gmobile/%{name}-%{version}.tar.xz
# Source0-md5:	efe12ba9b58bbf22ad0d52ac365e20c6
Patch0:		%{name}-udevdir.patch
URL:		https://gitlab.gnome.org/World/Phosh/gmobile
# rst2man
BuildRequires:	docutils
%{?with_apidocs:BuildRequires:	gi-docgen >= 2021.1}
BuildRequires:	glib2-devel >= 1:2.78
BuildRequires:	json-glib-devel >= 1.6.2
BuildRequires:	meson >= 0.58.0
BuildRequires:	ninja >= 1.5
BuildRequires:	pkgconfig
BuildRequires:	rpm-build >= 4.6
BuildRequires:	rpmbuild(macros) >= 2.042
BuildRequires:	tar >= 1:1.22
BuildRequires:	vala
BuildRequires:	xz
Requires:	glib2%{?_isa} >= 1:2.78
Requires:	json-glib%{?_isa} >= 1.6.2
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
gmobile carries some helpers for GNOME on mobile devices. Some of
those parts might move to glib or libgnome-desktop eventually. There
aren't any API stability guarantees at this point in time.

%description -l pl.UTF-8
gmobile gromadzi funkcje pomocnicze dla środowiska GNOME na
urządzeniach przenośnych. Niektóre elementy mogą być w przyszłości
przeniesione do bibliotek glib lub libgnome-desktop. Obecnie nie ma
żadnych gwarancji co do stabilności API.

%package devel
Summary:	Header files for gmobile library
Summary(pl.UTF-8):	Pliki nagłówkowe biblioteki gmobile
Group:		Development/Libraries
Requires:	%{name}%{?_isa} = %{version}-%{release}
Requires:	glib2-devel%{?_isa} >= 1:2.78
Requires:	json-glib-devel%{?_isa} >= 1.6.2

%description devel
Header files for gmobile library.

%description devel -l pl.UTF-8
Pliki nagłówkowe biblioteki gmobile.

%package static
Summary:	Static gmobile library
Summary(pl.UTF-8):	Statyczna biblioteka gmobile
Group:		Development/Libraries
Requires:	%{name}-devel%{?_isa} = %{version}-%{release}

%description static
Static gmobile library.

%description static -l pl.UTF-8
Statyczna biblioteka gmobile.

%package apidocs
Summary:	API documentation for gmobile library
Summary(pl.UTF-8):	Dokumentacja API biblioteki gmobile
Group:		Documentation
BuildArch:	noarch

%description apidocs
API documentation for gmobile library.

%description apidocs -l pl.UTF-8
Dokumentacja API biblioteki gmobile.

%package -n vala-gmobile
Summary:	Vala API for gmobile library
Summary(pl.UTF-8):	API języka Vala do biblioteki gmobile
Group:		Development/Libraries
Requires:	%{name}-devel = %{version}-%{release}
Requires:	vala
BuildArch:	noarch

%description -n vala-gmobile
Vala API for gmobile library.

%description -n vala-gmobile -l pl.UTF-8
API języka Vala do biblioteki gmobile.

%prep
%setup -q
%patch -P0 -p1

%build
%meson \
	%{!?with_static_libs:--default-library=shared} \
	%{?with_apidocs:-Dgtk_doc=true} \
	-Dman=true

%meson_build

%install
rm -rf $RPM_BUILD_ROOT

%meson_install

%if %{with apidocs}
install -d $RPM_BUILD_ROOT%{_gidocdir}
%{__mv} $RPM_BUILD_ROOT%{_docdir}/gmobile-0 $RPM_BUILD_ROOT%{_gidocdir}
%endif

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%doc NEWS README.md
%attr(755,root,root) %{_bindir}/gm-display-panel-preview
%attr(755,root,root) %{_bindir}/gm-display-panel-run-phosh
%attr(755,root,root) %{_bindir}/gm-timeout
%{_libdir}/libgmobile.so.0
%{_libdir}/girepository-1.0/Gm-0.typelib
/lib/udev/hwdb.d/61-gmobile-torch.hwdb
/lib/udev/hwdb.d/61-gmobile-wakeup.hwdb
/lib/udev/rules.d/61-gmobile.rules
%{_mandir}/man5/gmobile.udev.5*

%files devel
%defattr(644,root,root,755)
%{_libdir}/libgmobile.so
%{_includedir}/gmobile
%{_datadir}/gir-1.0/Gm-0.gir
%{_pkgconfigdir}/gmobile.pc

%if %{with static_libs}
%files static
%defattr(644,root,root,755)
%{_libdir}/libgmobile.a
%endif

%if %{with apidocs}
%files apidocs
%defattr(644,root,root,755)
%{_gidocdir}/gmobile-0
%endif

%files -n vala-gmobile
%defattr(644,root,root,755)
%{_datadir}/vala/vapi/gmobile.deps
%{_datadir}/vala/vapi/gmobile.vapi
