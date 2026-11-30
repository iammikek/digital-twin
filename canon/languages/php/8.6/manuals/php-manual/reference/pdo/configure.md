<!-- Source: PHP Documentation, php/doc-en, reference/pdo/configure.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Installation

`--disable-pdo`

1.  PDO and the [PDO_SQLITE](#ref.pdo-sqlite) driver are enabled by default. You may need to enable the PDO driver for your database of choice; consult the documentation for [database-specific PDO drivers](#pdo.drivers) to find out more about that.

    > [!NOTE]
    > When building PDO as a shared extension (*not recommended*) then all PDO drivers *must* be loaded *after* PDO itself.

2.  When installing PDO as a shared module, the php.ini file needs to be updated so that the PDO extension will be loaded automatically when PHP runs. You will also need to enable any database specific drivers there too; make sure that they are listed after the extension=pdo line, as PDO must be initialized before the database-specific extensions can be loaded. If you built PDO and the database-specific extensions statically, you can skip this step.

        extension=pdo

            

<!-- -->

1.  PDO is enabled by default. Enable the database-specific drivers in `php.ini` as needed. For example, this loads the [PDO_SQLITE](#ref.pdo-sqlite) driver but leaves the [PDO_ODBC](#ref.pdo-odbc) driver commented out:

        ;extension=pdo_odbc
        extension=pdo_sqlite

            

    The corresponding extension files should exist in the [extension_dir](#ini.extension-dir).

> [!NOTE]
> Remember that after making changes to your `php.ini` file you will need to restart PHP for your new configuration directives to take effect.
