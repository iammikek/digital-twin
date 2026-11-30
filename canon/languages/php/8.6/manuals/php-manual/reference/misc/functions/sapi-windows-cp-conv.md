<!-- Source: PHP Documentation, php/doc-en, reference/misc/functions/sapi-windows-cp-conv.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sapi_windows_cp_conv

Convert string from one codepage to another

# Description

    string sapi_windows_cp_conv(int $in_codepage, int $out_codepage, string $subject)

Convert string from one codepage to another.

# Parameters

`in_codepage`  
The codepage of the `subject` string. Either the codepage name or identifier.

`out_codepage`  
The codepage to convert the `subject` string to. Either the codepage name or identifier.

`subject`  
The string to convert.

# Return Values

The `subject` string converted to `out_codepage`, or `null` on failure.

# Errors/Exceptions

This function issues E_WARNING level errors, if invalid codepages are given, or if the subject is not valid for `in_codepage`.

# See Also

sapi_windows_cp_get

iconv
