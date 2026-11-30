<!-- Source: PHP Documentation, php/doc-en, reference/zip/functions/zip-entry-compressedsize.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

zip_entry_compressedsize

Retrieve the compressed size of a directory entry

# Description

    int zip_entry_compressedsize(resource $zip_entry)

Returns the compressed size of the specified directory entry.

# Parameters

`zip_entry`  
A directory entry returned by `zip_read`.

# Return Values

The compressed size, .

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | This function is deprecated in favor of the Object API, see ZipArchive::statIndex. |

# See Also

`zip_open`, `zip_read`
