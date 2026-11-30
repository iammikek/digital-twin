<!-- Source: PHP Documentation, php/doc-en, reference/rar/rarentry/isencrypted.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RarEntry::isEncrypted

Test whether an entry is encrypted

# Description

    bool RarEntry::isEncrypted()

Tests whether the current entry contents are encrypted.

> [!NOTE]
> The password used may differ between files inside the same RAR archive.

# Parameters

# Return Values

Returns `true` if the current entry is encrypted and `false` otherwise.
