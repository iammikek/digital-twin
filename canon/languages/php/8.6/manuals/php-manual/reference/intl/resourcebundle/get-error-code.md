<!-- Source: PHP Documentation, php/doc-en, reference/intl/resourcebundle/get-error-code.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ResourceBundle::getErrorCode

resourcebundle_get_error_code

Get bundle's last error code

# Description

    int ResourceBundle::getErrorCode()

    int resourcebundle_get_error_code(ResourceBundle $bundle)

Get error code from the last function performed by the bundle object.

# Parameters

`bundle`  
`ResourceBundle` object.

# Return Values

Returns error code from last bundle object call.

# Examples

<div class="example">

<div class="title">

`resourcebundle_get_error_code` example

</div>

```
<?php
$r = resourcebundle_create( 'es', "/usr/share/data/myapp");
echo $r['somestring'];
if(intl_is_failure(resourcebundle_get_error_code($r))) {
    report_error("Bundle error");
}
?>

   
```

</div>

<div class="example">

<div class="title">

OO example

</div>

```
<?php
$r = new ResourceBundle( 'es', "/usr/share/data/myapp");
echo $r['somestring'];
if(intl_is_failure(ResourceBundle::getErrorCode($r))) {
    report_error("Bundle error");
}
?>

   
```

</div>

# See Also

`resourcebundle_get_error_message`, `intl_get_error_code`, `intl_is_failure`
