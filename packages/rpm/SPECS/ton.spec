Name:           ton
Version:        dev
Release:        %{releasever}
Summary:        The Open Network
URL:            https://ton.org
License:        LGPLv2
Source0:        ton.tar.gz
Provides:       %{_bindir}/create-state, %{_bindir}/fift
Requires:       fuse

# Preserve the upstream AppImages and avoid duplicate build-ID links.
%global __os_install_post %{__brp_compress}
%global _build_id_links none
# Keep the AppImage payload within the repository file size limit.
%global _binary_payload w8.xzdio
%global __provides_exclude_from %{_libdir}
%global __requires_exclude ^(/usr/bin/create-state|/usr/bin/fift)$

%description
A collection of The Open Network core software and utilities.

%prep
%autosetup -c

%build

%install
mkdir -p %{buildroot}/%{_bindir} %{buildroot}/%{_libdir} %{buildroot}/%{_datadir}

cp -ar bin/* %{buildroot}/%{_bindir}
cp -ar lib/* %{buildroot}/%{_libdir}
cp -ar share/* %{buildroot}/%{_datadir}

%files
%{_bindir}/*
%{_libdir}/*
%{_datadir}/*
