<!-- Source: PHP Documentation, php/doc-en, reference/mysql/reference.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Notes

> [!NOTE]
> Most MySQL functions accept `link_identifier` as the last optional parameter. If it is not provided, last opened connection is used. If it doesn't exist, connection is tried to establish with default parameters defined in `php.ini`. If it is not successful, functions return `false`.
