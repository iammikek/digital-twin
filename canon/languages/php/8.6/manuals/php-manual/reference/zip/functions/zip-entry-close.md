<!-- Source: PHP Documentation, php/doc-en, reference/zip/functions/zip-entry-close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

zip_entry_close

Close a directory entry

# Description

    bool zip_entry_close(resource $zip_entry)

Closes the specified directory entry.

# Parameters

`zip_entry`  
A directory entry previously opened `zip_entry_open`.

# Return Values

# Changelog

| Version | Description                                             |
|---------|---------------------------------------------------------|
| 8.0.0   | This function is deprecated in favor of the Object API. |

# See Also

`zip_entry_open`, `zip_entry_read`
