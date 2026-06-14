# openssl35-el7-rpm

Unofficial private OpenSSL 3.5.x RPM package for CentOS 7.

This package installs OpenSSL 3.5.x under `/opt/openssl35`. It does not replace the system OpenSSL libraries provided by CentOS 7.

## Disclaimer

This is an unofficial, personal RPM packaging project for CentOS 7.

This package is not provided, endorsed, reviewed, or supported by the CentOS Project, Red Hat, AlmaLinux OS Foundation, or the AlmaLinux project.

Use at your own risk.

CentOS 7 is already EOL. Migration to AlmaLinux 8 or later is strongly recommended. This package is intended only as temporary compatibility support for environments that cannot migrate immediately.

## Purpose

This package is intended for:

* OpenSSL 3.5.x evaluation on CentOS 7
* application-specific OpenSSL testing
* compatibility testing
* private OpenSSL evaluation
* temporary migration support for legacy CentOS 7 environments

## License

OpenSSL itself is licensed under the Apache License 2.0.

This RPM packaging project follows the same license unless otherwise noted.

See the upstream OpenSSL license for details.

## Install

```bash
sudo yum install ./openssl35-3.5.*.el7.x86_64.rpm
```

Verify:

```bash
/opt/openssl35/bin/openssl version -a
ldd /opt/openssl35/bin/openssl | grep -E 'ssl|crypto'
readelf -d /opt/openssl35/bin/openssl | grep -E 'RPATH|RUNPATH'
```

Expected library path:

```text
/opt/openssl35/lib64/libssl.so.3
/opt/openssl35/lib64/libcrypto.so.3
```

## Build integration

Applications must be explicitly built or configured to use `/opt/openssl35`.

Common build environment:

```bash
export CPPFLAGS="-I/opt/openssl35/include"
export LDFLAGS="-L/opt/openssl35/lib64 -Wl,-rpath,/opt/openssl35/lib64"
export PKG_CONFIG_PATH="/opt/openssl35/lib64/pkgconfig"
```

## Nginx example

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

The exact build options depend on the Postfix spec file and local packaging policy, but the important point is that the Postfix build must explicitly use the OpenSSL headers and libraries under `/opt/openssl35`.

Verify:

```bash
ldd /usr/sbin/postfix | grep -E 'ssl|crypto'
ldd /usr/libexec/postfix/smtpd | grep -E 'ssl|crypto'
```

## STARTTLS note

For STARTTLS testing, rebuild the component that actually terminates STARTTLS.

Examples:

* If Postfix handles STARTTLS, rebuild Postfix with `/opt/openssl35`.
* If Dovecot handles STARTTLS, rebuild Dovecot with `/opt/openssl35`.
* If Nginx handles HTTPS/TLS, rebuild Nginx with `/opt/openssl35`.
* If Apache httpd handles HTTPS/TLS, rebuild Apache httpd or mod_ssl with `/opt/openssl35`.

Nginx and Apache are only relevant when they terminate TLS/HTTPS.

## RPM dependency note

This package is intended to be used explicitly as `openssl35`.

It should not replace or provide generic system OpenSSL capabilities.

Applications that use this package should explicitly depend on:

```spec
BuildRequires: openssl35-devel
Requires: openssl35-libs
```

and should be built with `/opt/openssl35` specified.

## Build environment

This package can be built for CentOS 7 using mock from a newer build host, for example AlmaLinux 8.

Example result:

```text
Config: centos+epel-7-x86_64
Package: openssl35-3.5.7-1.el7.x86_64.rpm
```

The resulting package is intended for CentOS 7 compatible environments.

## Notes

This package is for explicit, application-specific use only.

Do not use it as a drop-in replacement for the system OpenSSL package.

