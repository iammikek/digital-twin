<!-- Source: PHP Documentation, php/doc-en, reference/xmlrpc/functions/xmlrpc-get-type.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

xmlrpc_get_type

Gets xmlrpc type for a PHP value

# Description

    string xmlrpc_get_type(mixed $value)

This function is especially useful for base64 and datetime strings.

# Parameters

`value`  
PHP value

# Return Values

Returns the XML-RPC type.

# Examples

<div class="example">

<div class="title">

XML-RPC type example

</div>

```
<?php
echo xmlrpc_get_type(null) . "\n"; // base64
echo xmlrpc_get_type(false) . "\n"; // boolean
echo xmlrpc_get_type(1) . "\n"; // int
echo xmlrpc_get_type(1.0) . "\n"; // double
echo xmlrpc_get_type("") . "\n"; // string
echo xmlrpc_get_type(array()) . "\n"; // array
echo xmlrpc_get_type(new stdClass) . "\n"; // array
echo xmlrpc_get_type(STDIN) . "\n"; // int
?>

    
```

</div>

# See Also

`xmlrpc_set_type`
