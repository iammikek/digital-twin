<!-- Source: PHP Documentation, php/doc-en, reference/zip/functions/zip-read.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

zip_read

Read next entry in a ZIP file archive

# Description

    resource zip_read(resource $zip)

Reads the next entry in a zip file archive.

# Parameters

`zip`  
A ZIP file previously opened with `zip_open`.

# Return Values

Returns a directory entry resource for later use with the `zip_entry_...` functions, or `false` if there are no more entries to read, or an error code if an error occurred.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | This function is deprecated in favor of the Object API, see ZipArchive::statIndex. |

# See Also

`zip_open`, `zip_close`, `zip_entry_open`, `zip_entry_read`
