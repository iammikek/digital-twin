<!-- Source: PHP Documentation, php/doc-en, reference/radius/functions/radius-auth-open.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

radius_auth_open

Creates a Radius handle for authentication

# Description

    resource radius_auth_open()

# Parameters

# Return Values

Returns a handle on success, `false` on error. This function only fails if insufficient memory is available.

# Examples

<div class="example">

<div class="title">

`radius_auth_open` example

</div>

```
<?php
$radh = radius_auth_open()
    or die ("Could not create handle");
echo "Handle successfully created";
?>

   
```

</div>
