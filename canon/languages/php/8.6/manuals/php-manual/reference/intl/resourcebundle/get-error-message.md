<!-- Source: PHP Documentation, php/doc-en, reference/intl/resourcebundle/get-error-message.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ResourceBundle::getErrorMessage

resourcebundle_get_error_message

Get bundle's last error message

# Description

    string ResourceBundle::getErrorMessage()

    string resourcebundle_get_error_message(ResourceBundle $bundle)

Get error message from the last function performed by the bundle object.

# Parameters

`bundle`  
`ResourceBundle` object.

# Return Values

Returns error message from last bundle object's call.

# Examples

<div class="example">

<div class="title">

`resourcebundle_get_error_message` example

</div>

```
<?php
$r = resourcebundle_create( 'es', "/usr/share/data/myapp");
echo $r['somestring'];
if(intl_is_failure(resourcebundle_get_error_code($r))) {
    report_error("Bundle error: ".resourcebundle_get_error_message($r));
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
    report_error("Bundle error: ".ResourceBundle::getErrorMessage($r));
}
?>

   
```

</div>

# See Also

`resourcebundle_get_error_code`, `intl_get_error_code`, `intl_is_failure`
