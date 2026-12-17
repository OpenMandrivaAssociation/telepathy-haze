Name:		telepathy-haze
Version:	0.8.1
Release:	1
Summary:	A multiprotocol connection manager based on pidgin
Group:		Networking/Instant messaging
License:	GPLv2+
URL:		https://telepathy.freedesktop.org/wiki/
Source0:	http://telepathy.freedesktop.org/releases/%{name}/%{name}-%{version}.tar.gz
# dropped (no longer applies): Patch0:		telepathy-haze-pidgin-2.10.12-compat.patch
# dropped (no longer applies): Patch1:		telepathy-haze-0.8.1-crash.patch
BuildRequires:	autoconf
BuildRequires:	automake
BuildRequires:	libtool-base
BuildRequires:	slibtool
BuildRequires:	make
BuildRequires:	telepathy-glib-devel >= 0.9.2
BuildRequires:	pkgconfig(purple) >= 2.6
BuildRequires:	xsltproc
BuildRequires:	python
Requires:	telepathy-filesystem
Suggests:	pidgin-plugins

%description
This connection manager allows you to use libpurple, pidgin backend, with 
telepathy, allowing you to access to numerous instant messaging network with
telepathy enabled software, such as empathy.

%files
%doc AUTHORS NEWS
%{_datadir}/dbus-1/services/*.service
#%{_datadir}/telepathy/managers/*.manager
%{_mandir}/man*/*.*
%{_libexecdir}/%{name}

#--------------------------------------------------------------------

%prep
%autosetup -p1

%build
# Clang rejects the generated Telepathy stubs' function-pointer types.
export CFLAGS="%{optflags} -Wno-incompatible-function-pointer-types"
%configure PYTHON=%{__python}
%make_build

%install
%make_install
