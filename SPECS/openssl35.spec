%global debug_package %{nil}
%global openssl35_prefix /opt/openssl35

%global __provides_exclude_from ^%{openssl35_prefix}/.*\\.so.*$
%global __requires_exclude ^lib(ssl|crypto)\\.so\\.3.*$

Name:           openssl35
Version:        3.5.10
Release:        1%{?dist}
Summary:        Private OpenSSL 3.5.10 LTS build for applications

License:        Apache-2.0
URL:            https://www.openssl.org/
Source0:        openssl-%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  perl-core
BuildRequires:  zlib-devel

Provides:       openssl35-libs = %{version}-%{release}
Provides:       openssl35-devel = %{version}-%{release}

%description
Private OpenSSL 3.5.10 LTS build for applications.

This package installs OpenSSL 3.5.10 under %{openssl35_prefix}.
It is designed to coexist with the system OpenSSL libraries provided
by CentOS 7 and does not replace the system OpenSSL installation.

%prep
%setup -q -n openssl-%{version}

%build
./Configure linux-x86_64 shared zlib --prefix=%{openssl35_prefix} --openssldir=%{openssl35_prefix}/ssl --libdir=lib64 -fPIC -Wl,-rpath,%{openssl35_prefix}/lib64

make %{?_smp_mflags}

%install
rm -rf %{buildroot}

make install_sw DESTDIR=%{buildroot}

mkdir -p %{buildroot}%{_sysconfdir}/ld.so.conf.d
echo "%{openssl35_prefix}/lib64" > %{buildroot}%{_sysconfdir}/ld.so.conf.d/openssl35.conf

%post
/sbin/ldconfig

%postun
/sbin/ldconfig

%files
%{openssl35_prefix}
%config(noreplace) %{_sysconfdir}/ld.so.conf.d/openssl35.conf

%changelog
* Wed Sep 30 2026 Akiyoshi Kurita <weibu@redadmin.org> - 3.5.9-1
- Update to OpenSSL 3.5.9 LTS for EL7

* Mon Aug 31 2026 Akiyoshi Kurita <weibu@redadmin.org> - 3.5.8-1
- Update to OpenSSL 3.5.8 LTS for EL7
