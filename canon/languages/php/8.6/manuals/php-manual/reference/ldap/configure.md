<!-- Source: PHP Documentation, php/doc-en, reference/ldap/configure.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installation

LDAP support in PHP is not enabled by default. You will need to use the `--with-ldap[=DIR]` configuration option when compiling PHP to enable LDAP support. DIR is the LDAP base install directory. To enable SASL support, be sure `--with-ldap-sasl[=DIR]` is used, and that `sasl.h` exists on the system.

> [!NOTE]
> `libeay32.dll` and `ssleay32.dll`, or, as of OpenSSL 1.1 `libcrypto-*.dll` and `libssl-*.dll`

In order to use Oracle LDAP libraries, proper [Oracle environment](#oci8.requirements) has to be set.
