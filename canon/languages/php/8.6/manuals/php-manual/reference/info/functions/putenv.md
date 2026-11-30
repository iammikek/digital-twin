<!-- Source: PHP Documentation, php/doc-en, reference/info/functions/putenv.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

putenv

Sets the value of an environment variable

# Description

    bool putenv(string $assignment)

Adds `assignment` to the server environment. The environment variable will only exist for the duration of the current request. At the end of the request the environment is restored to its original state.

# Parameters

`assignment`  
The setting, like `"FOO=BAR"`

# Return Values

# Examples

<div class="example">

<div class="title">

Setting an environment variable

</div>

```
<?php
putenv("UNIQID=$uniqid");
?>

    
```

</div>

# See Also

`getenv`, `apache_setenv`
