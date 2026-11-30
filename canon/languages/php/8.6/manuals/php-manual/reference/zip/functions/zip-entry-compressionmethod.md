<!-- Source: PHP Documentation, php/doc-en, reference/zip/functions/zip-entry-compressionmethod.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

zip_entry_compressionmethod

Retrieve the compression method of a directory entry

# Description

    string zip_entry_compressionmethod(resource $zip_entry)

Returns the compression method of the directory entry specified by `zip_entry`.

# Parameters

`zip_entry`  
A directory entry returned by `zip_read`.

# Return Values

The compression method, .

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | This function is deprecated in favor of the Object API, see ZipArchive::statIndex. |

# See Also

`zip_open`, `zip_read`
