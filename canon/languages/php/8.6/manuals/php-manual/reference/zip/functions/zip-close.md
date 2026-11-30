<!-- Source: PHP Documentation, php/doc-en, reference/zip/functions/zip-close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

zip_close

Close a ZIP file archive

# Description

    void zip_close(resource $zip)

Closes the given ZIP file archive.

# Parameters

`zip`  
A ZIP file previously opened with `zip_open`.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | This function is deprecated in favor of the Object API, see ZipArchive::close. |

# See Also

`zip_open`, `zip_read`
