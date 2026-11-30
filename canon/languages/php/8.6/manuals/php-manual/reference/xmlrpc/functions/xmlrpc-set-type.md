<!-- Source: PHP Documentation, php/doc-en, reference/xmlrpc/functions/xmlrpc-set-type.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

xmlrpc_set_type

Sets xmlrpc type, base64 or datetime, for a PHP string value

# Description

    bool xmlrpc_set_type(string $value, string $type)

Sets xmlrpc type, base64 or datetime, for a PHP string value.

# Parameters

`value`  
Value to set the type

`type`  
'base64' or 'datetime'

# Return Values

If successful, `value` is converted to an object.

# Errors/Exceptions

Issues E_WARNING with type unsupported by XMLRPC.

# Examples

<div class="example">

<div class="title">

A `xmlrpc_set_type` example

</div>

```
<?php

$params = date("Ymd\TH:i:s", time());
xmlrpc_set_type($params, 'datetime');
echo xmlrpc_encode($params);

?>

    
```

```
<?xml version="1.0" encoding="utf-8"?>
<params>
<param>
 <value>
  <dateTime.iso8601>20090322T23:43:03</dateTime.iso8601>
 </value>
</param>
</params>

    
```

</div>
