<!-- Source: PHP Documentation, php/doc-en, reference/taint/functions/untaint.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

untaint

Remove the taint mark from strings

# Description

    bool untaint(string $string, string $strings)

Clears the taint mark on the given strings.

The mark is stored on the string itself, not on the variable, so this clears it for every variable sharing the same string at once. Use it to whitelist values you have validated yourself, for example after a strict allow-list check.

# Parameters

`string`  
A variable holding the string to clean.

`strings`  
Further variables to clean.

# Return Values

Always returns `true`. When [taint.enable](#ini.taint.enable) is off, the function does nothing and still returns `true`.

# Examples

<div class="example">

<div class="title">

`untaint` example

</div>

```
<?php
$id = "42";
taint($id);
if (preg_match('/^\d+$/', $id)) {
    // strictly validated as digits: safe to trust
    untaint($id);
}
var_dump(is_tainted($id));
?>

   
```

    bool(false)

       

</div>

# Notes

> [!NOTE]
> Only string values can carry the mark; passing a non-string is a no-op.

# See Also

`taint`, `is_tainted`
