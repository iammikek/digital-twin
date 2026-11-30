<!-- Source: PHP Documentation, php/doc-en, reference/fileinfo/functions/finfo-close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

finfo_close

Close finfo instance

# Description

    true finfo_close(finfo $finfo)

This function used to close the instance opened by `finfo_open` until PHP 7.4, but it's a no-op since the `finfo` resource to object conversion done in PHP 8.0, and has been deprecated in PHP 8.5.

# Parameters

`finfo`  

# Return Values

# Changelog

| Version | Description                                               |
|---------|-----------------------------------------------------------|
| 8.5.0   | This function has been deprecated.                        |
| 8.5.0   | The return type is `true` now; previously, it was `bool`. |
| 8.1.0   | This function is a NOP now.                               |
