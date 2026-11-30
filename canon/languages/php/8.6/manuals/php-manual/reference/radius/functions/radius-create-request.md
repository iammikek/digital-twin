<!-- Source: PHP Documentation, php/doc-en, reference/radius/functions/radius-create-request.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

radius_create_request

Create accounting or authentication request

# Description

    bool radius_create_request(resource $radius_handle, int $type)

A Radius request consists of a code specifying the kind of request, and zero or more attributes which provide additional information. To begin constructing a new request, call `radius_create_request`.

> [!NOTE]
> Attention: You must call this function, before you can put any attribute!

# Parameters

`radius_handle`  

`type`  
Type is `RADIUS_ACCESS_REQUEST` or `RADIUS_ACCOUNTING_REQUEST`.

# Return Values

# Examples

<div class="example">

<div class="title">

`radius_create_request` example

</div>

```
<?php
if (!radius_create_request($res, RADIUS_ACCESS_REQUEST)) {
    echo 'RadiusError:' . radius_strerror($res). "\n<br />";
    exit;
}
?>

   
```

</div>

# See Also

radius_send_request
