# openssl35-el7-rpm

Unofficial private OpenSSL 3.5.x RPM package for CentOS 7.

This package installs OpenSSL 3.5.x under:

```text
/opt/openssl35
```

It is designed to coexist with the system OpenSSL libraries provided by CentOS 7 and does not replace or overwrite the system OpenSSL installation.

## Disclaimer

This is an unofficial, personal RPM packaging project for CentOS 7.

This package is not provided, endorsed, reviewed, or supported by the CentOS Project, Red Hat, AlmaLinux OS Foundation, or the AlmaLinux project.

Use at your own risk.

CentOS 7 is EOL. Migration to AlmaLinux 8 or later is strongly recommended.

This package is intended only as temporary compatibility support for legacy environments that cannot migrate immediately.

## Purpose

This package is intended for:

* OpenSSL 3.5.x evaluation on CentOS 7
* post-quantum cryptography testing
* application-specific OpenSSL testing
* TLS compatibility testing
* private OpenSSL evaluation
* temporary migration support for legacy CentOS 7 environments

It is not intended to replace the CentOS 7 system OpenSSL packages.

## Installation layout

OpenSSL 3.5.x is installed under:

```text
/opt/openssl35
```

Important paths include:

```text
/opt/openssl35/bin/openssl
/opt/openssl35/include
/opt/openssl35/lib64/libssl.so.3
/opt/openssl35/lib64/libcrypto.so.3
/opt/openssl35/lib64/pkgconfig
```

The RPM also installs:

```text
/etc/ld.so.conf.d/openssl35.conf
```

containing:

```text
/opt/openssl35/lib64
```

The dynamic linker cache is updated automatically during package installation and removal.

## Coexistence with CentOS 7 OpenSSL

CentOS 7 normally provides OpenSSL 1.0.2 libraries such as:

```text
/lib64/libssl.so.1.0.2k
/lib64/libcrypto.so.1.0.2k
```

This package provides OpenSSL 3.5 libraries under:

```text
/opt/openssl35/lib64/libssl.so.3
/opt/openssl35/lib64/libcrypto.so.3
```

Because the libraries use different SONAMEs, the CentOS 7 system OpenSSL and OpenSSL 3.5 can coexist on the same system.

Example:

```bash
ldconfig -p | grep -E 'libssl|libcrypto'
```

Expected entries include both the system libraries and the private OpenSSL 3.5 libraries.

For example:

```text
libssl.so.3 => /opt/openssl35/lib64/libssl.so.3
libcrypto.so.3 => /opt/openssl35/lib64/libcrypto.so.3

libssl.so.1.0.2k => /lib64/libssl.so.1.0.2k
libcrypto.so.1.0.2k => /lib64/libcrypto.so.1.0.2k
```

## License

OpenSSL itself is licensed under the Apache License 2.0.

This RPM packaging project follows the same license unless otherwise noted.

See the upstream OpenSSL license for details.

## Install

```bash
sudo yum install ./openssl35-3.5.*.el7.x86_64.rpm
```

Verify the installed OpenSSL version:

```bash
/opt/openssl35/bin/openssl version -a
```

Check runtime libraries:

```bash
ldd /opt/openssl35/bin/openssl
```

Expected OpenSSL library paths:

```text
libssl.so.3 => /opt/openssl35/lib64/libssl.so.3
libcrypto.so.3 => /opt/openssl35/lib64/libcrypto.so.3
```

The runtime search path can also be inspected with:

```bash
readelf -d /opt/openssl35/bin/openssl | grep -E 'RPATH|RUNPATH'
```

The dynamic linker configuration can be checked with:

```bash
cat /etc/ld.so.conf.d/openssl35.conf
ldconfig -p | grep -E 'libssl|libcrypto'
```

## Build integration

Installing this RPM does not automatically make applications build against OpenSSL 3.5.

Applications must explicitly use `/opt/openssl35` during compilation.

A common build environment is:

```bash
export CPPFLAGS="-I/opt/openssl35/include"
export LDFLAGS="-L/opt/openssl35/lib64 -Wl,-rpath,/opt/openssl35/lib64"
export PKG_CONFIG_PATH="/opt/openssl35/lib64/pkgconfig"
```

This is especially important because both the CentOS 7 system OpenSSL development libraries and OpenSSL 3.5 may exist on the same machine.

## Nginx example

Example configuration for dynamically linking Nginx against OpenSSL 3.5:

```bash
./configure \
  --with-http_ssl_module \
  --with-cc-opt="-I/opt/openssl35/include" \
  --with-ld-opt="-L/opt/openssl35/lib64 -Wl,-rpath,/opt/openssl35/lib64"

make
make install
```

Verify:

```bash
ldd /path/to/nginx | grep -E 'ssl|crypto'
```

Expected OpenSSL 3.5 libraries:

```text
/opt/openssl35/lib64/libssl.so.3
/opt/openssl35/lib64/libcrypto.so.3
```

## Apache httpd / mod_ssl example

```bash
./configure \
  --enable-ssl \
  --with-ssl=/opt/openssl35

make
make install
```

Verify:

```bash
ldd /path/to/mod_ssl.so | grep -E 'ssl|crypto'
```

## Postfix example

For STARTTLS testing with Postfix, rebuild Postfix against `/opt/openssl35`.

The exact build options depend on the Postfix spec file and local packaging policy.

The important point is that the Postfix build must explicitly use the OpenSSL headers and libraries under:

```text
/opt/openssl35
```

Verify the resulting binaries:

```bash
ldd /usr/sbin/postfix | grep -E 'ssl|crypto'
ldd /usr/libexec/postfix/smtpd | grep -E 'ssl|crypto'
```

## STARTTLS note

For STARTTLS testing, rebuild the component that actually terminates the TLS connection.

Examples:

* If Postfix handles SMTP STARTTLS, rebuild Postfix against `/opt/openssl35`.
* If Dovecot handles IMAP or POP3 STARTTLS, rebuild Dovecot against `/opt/openssl35`.
* If Nginx terminates HTTPS/TLS, rebuild Nginx against `/opt/openssl35`.
* If Apache httpd/mod_ssl terminates HTTPS/TLS, rebuild Apache or mod_ssl against `/opt/openssl35`.

Rebuilding Nginx or Apache does not affect STARTTLS handled by another application.

## RPM dependency model

This package is intentionally isolated from the system OpenSSL RPM dependency namespace.

Libraries under `/opt/openssl35` should not be exported as generic RPM Provides such as:

```text
libssl.so.3()(64bit)
libcrypto.so.3()(64bit)
```

This prevents the private OpenSSL package from accidentally satisfying dependencies intended for operating system OpenSSL packages.

The RPM instead provides private package capabilities:

```text
openssl35-libs
openssl35-devel
```

Applications packaged specifically for this OpenSSL build may use:

```spec
BuildRequires: openssl35-devel
Requires: openssl35-libs
```

and should explicitly build against:

```text
/opt/openssl35
```

## Build environment

This package can be built for CentOS 7 using Mock from a newer EL build host, such as AlmaLinux 8.

Example:

```bash
mock -r centos+epel-7-x86_64 \
  /root/rpmbuild/SRPMS/openssl35-3.5.8-1.el7.src.rpm
```

Example result:

```text
Config: centos+epel-7-x86_64
Package: openssl35-3.5.8-1.el7.x86_64.rpm
```

The resulting package is intended for CentOS 7 compatible environments.

## Verification

Verify that the private OpenSSL binary uses the expected libraries:

```bash
ldd /opt/openssl35/bin/openssl
```

Verify that both system OpenSSL and OpenSSL 3.5 libraries are registered:

```bash
ldconfig -p | grep -E 'libssl|libcrypto'
```

Verify an application built against OpenSSL 3.5:

```bash
ldd /path/to/application | grep -E 'ssl|crypto'
```

The expected OpenSSL 3.5 paths are:

```text
/opt/openssl35/lib64/libssl.so.3
/opt/openssl35/lib64/libcrypto.so.3
```

## Notes

This package is for explicit, application-specific use only.

Do not use it as a drop-in replacement for the CentOS 7 system OpenSSL package.

The system OpenSSL libraries should remain installed and managed by the operating system.

