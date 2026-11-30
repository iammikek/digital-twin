<!-- Source: PHP Documentation, php/doc-en, reference/misc/functions/sapi-windows-cp-get.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sapi_windows_cp_get

Get current codepage

# Description

    int sapi_windows_cp_get([string $kind = ""])

Gets the current codepage.

# Parameters

`kind`  
The kind of operating system codepage to get, either `'ansi'` or `'oem'`. Any other value refers to the current codepage of the process.

# Return Values

If `kind` is `'ansi'`, the current ANSI code page of the operating system is returned. If `kind` is `'oem'`, the current OEM code page of the operating system is returned. Otherwise, the current codepage of the process is returned.

# See Also

sapi_windows_cp_set
