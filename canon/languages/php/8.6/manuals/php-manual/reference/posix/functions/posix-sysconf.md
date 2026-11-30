<!-- Source: PHP Documentation, php/doc-en, reference/posix/functions/posix-sysconf.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

posix_sysconf

Returns system runtime information

# Description

    int posix_sysconf(int $conf_id)

Returns system runtime information.

# Parameters

`conf_id`  
Identifier of the variable with the following constants `POSIX_SC_ARG_MAX`, `POSIX_SC_PAGESIZE`, `POSIX_SC_NPROCESSORS_CONF`, `POSIX_SC_NPROCESSORS_ONLN`, `POSIX_SC_CHILD_MAX`, `POSIX_SC_CLK_TCK`, `POSIX_SC_OPEN_MAX`

# Return Values

Returns the numeric value related to `conf_id`

# Examples

<div id="function.posix-sysconf.example.basic" class="example">

<div class="title">

`posix_sysconf` example

</div>

Returns the number of active cpus.

```
<?php
echo posix_sysconf(POSIX_SC_NPROCESSORS_ONLN);
?>

   
```

    2

       

</div>
