<!-- Source: PHP Documentation, php/doc-en, reference/pcre/functions/preg-last-error.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

preg_last_error

Returns the error code of the last PCRE regex execution

# Description

    int preg_last_error()

Returns the error code of the last PCRE regex execution.

<div class="example">

<div class="title">

`preg_last_error` example

</div>

```
<?php

preg_match('/(?:\D+|<\d+>)*[!?]/', 'foobar foobar foobar');

if (preg_last_error() == PREG_BACKTRACK_LIMIT_ERROR) {
    echo 'Backtrack limit was exhausted!';
}

?>

    
```

    Backtrack limit was exhausted!

        

</div>

# Parameters

# Return Values

Returns one of the following constants ([explained on their own page](#pcre.constants)): `PREG_NO_ERROR`, `PREG_INTERNAL_ERROR`, `PREG_BACKTRACK_LIMIT_ERROR` (see also [pcre.backtrack_limit](#ini.pcre.backtrack-limit)), `PREG_RECURSION_LIMIT_ERROR` (see also [pcre.recursion_limit](#ini.pcre.recursion-limit)), `PREG_BAD_UTF8_ERROR`, `PREG_BAD_UTF8_OFFSET_ERROR`, `PREG_JIT_STACKLIMIT_ERROR`

# See Also

`preg_last_error_msg`
