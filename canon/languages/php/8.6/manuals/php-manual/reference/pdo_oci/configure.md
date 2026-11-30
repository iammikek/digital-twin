<!-- Source: PHP Documentation, php/doc-en, reference/pdo_oci/configure.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installation

If the Oracle Database is on the same machine as PHP, the database software already contains the necessary libraries. When PHP is on a different machine, use the free [Oracle Instant Client](https://www.oracle.com/database/technologies/instant-client.html) libraries. For details refer to the [OCI8 Requirements](#oci8.requirements) section.

## PHP 8.4

8.4.0

<https://pecl.php.net/package/PDO_OCI>.

## PHP \< 8.4

Use `--with-pdo-oci[=DIR]` to install the PDO Oracle OCI extension, where the optional `[=DIR]` is the Oracle Home directory. `[=DIR]` defaults to the `$ORACLE_HOME` environment variable.

Use `--with-pdo-oci=instantclient,prefix,version` for an Oracle Instant Client SDK, where prefix and version are configured.

        
    // Using $ORACLE_HOME
    $ ./configure --with-pdo-oci

    // Using OIC for Linux with 10.2.0.3 RPMs with a /usr prefix
    $ ./configure --with-pdo-oci=instantclient,/usr,10.2.0.3
