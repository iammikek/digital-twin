<!-- Source: PHP Documentation, php/doc-en, reference/zip/functions/zip-entry-read.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

zip_entry_read

Read from an open directory entry

# Description

    string zip_entry_read(resource $zip_entry, [int $len = 1024])

Reads from an open directory entry.

# Parameters

`zip_entry`  
A directory entry returned by `zip_read`.

`len`  
The number of bytes to return.

> [!NOTE]
> This should be the uncompressed length you wish to read.

# Return Values

Returns the data read, empty string on end of a file, or `false` on error.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | This function is deprecated in favor of the Object API, see ZipArchive::getFromIndex. |

# See Also

`zip_entry_open`, `zip_entry_close`, `zip_entry_filesize`
