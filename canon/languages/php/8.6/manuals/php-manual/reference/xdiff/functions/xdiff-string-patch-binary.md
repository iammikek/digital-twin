<!-- Source: PHP Documentation, php/doc-en, reference/xdiff/functions/xdiff-string-patch-binary.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

xdiff_string_patch_binary

Alias of

xdiff_string_bpatch

# Description

    string xdiff_string_patch_binary(string $str, string $patch)

Patches a string `str` with a binary `patch`. This function accepts patches created both via `xdiff_string_bdiff` and `xdiff_string_rabdiff` functions or their file counterparts.

Starting with version 1.5.0 this function is an alias of `xdiff_string_bpatch`.

# Parameters

`str`  
The original binary string.

`patch`  
The binary patch string.

# Return Values

Returns the patched string, or `false` on error.

# See Also

`xdiff_string_bpatch`, `xdiff_string_bdiff`, `xdiff_string_rabdiff`
