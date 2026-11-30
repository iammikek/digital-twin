<!-- Source: PHP Documentation, php/doc-en, reference/radius/functions/radius-acct-open.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

radius_acct_open

Creates a Radius handle for accounting

# Description

    resource radius_acct_open()

# Parameters

# Return Values

Returns a handle on success, `false` on error. This function only fails if insufficient memory is available.

# Examples

<div class="example">

<div class="title">

`radius_acct_open` example

</div>

```
<?php
$res = radius_acct_open ()
    or die ("Could not create handle");
print "Handle successfully created";
?>

   
```

</div>
