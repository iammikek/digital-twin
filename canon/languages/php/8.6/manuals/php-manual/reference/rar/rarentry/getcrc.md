<!-- Source: PHP Documentation, php/doc-en, reference/rar/rarentry/getcrc.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RarEntry::getCrc

Get CRC of the entry

# Description

    string RarEntry::getCrc()

Returns an hexadecimal string representation of the CRC of the archive entry.

# Parameters

# Return Values

Returns the CRC of the archive entry or `false` on error.

# Changelog

| Version | Description |
|----|----|
| PECL rar 2.0.0 | This method now returns correct values for multiple volume archives. |
