<!-- Source: PHP Documentation, php/doc-en, reference/taint/functions/taint.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

taint

Mark strings as tainted

# Description

    bool taint(string $string, string $strings)

Manually marks the given strings as tainted, as if they had arrived from user input. The variables are passed by reference, but the mark itself is stored on the string rather than on the variable: every variable sharing the same string becomes tainted at once.

This is mainly useful for testing, and for simulating user input in CLI scripts where the [\$\_GET](#reserved.variables.get), [\$\_POST](#reserved.variables.post) and [\$\_COOKIE](#reserved.variables.cookies) superglobals are not populated.

# Parameters

`string`  
A variable holding the string to mark.

`strings`  
Further variables to mark.

# Return Values

Always returns `true`. When [taint.enable](#ini.taint.enable) is off, the function does nothing and still returns `true`.

# Examples

<div class="example">

<div class="title">

`taint` example

</div>

```
<?php
$name = "world";
taint($name);
var_dump(is_tainted($name));
?>

   
```

    bool(true)

       

</div>

# Notes

> [!NOTE]
> Only non-empty strings are marked; variables holding other types, or empty strings, are silently ignored.

> [!NOTE]
> Interned, persistent and permanent strings (string literals, opcache shared strings) can never carry the mark and are silently skipped.

# See Also

`untaint`, `is_tainted`
