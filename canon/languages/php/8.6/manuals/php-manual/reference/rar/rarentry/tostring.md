<!-- Source: PHP Documentation, php/doc-en, reference/rar/rarentry/tostring.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

RarEntry::\_\_toString

Get text representation of entry

# Description

    string RarEntry::__toString()

RarEntry::\_\_toString returns a textual representation for this entry. It includes whether the entry is a file or a directory (symbolic links and other special objects will be treated as files), the UTF-8 name of the entry and its CRC. The form and content of this representation may be changed in the future, so they cannot be relied upon.

# Parameters

# Return Values

A textual representation for the entry.
