<!-- Source: PHP Documentation, php/doc-en, reference/var/functions/get-resource-id.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

get_resource_id

Returns an integer identifier for the given resource

# Description

    int get_resource_id(resource $resource)

This function provides a type-safe way for generating the integer identifier for a resource.

# Parameters

`resource`  
The evaluated resource handle.

# Return Values

The `int` identifier for the given `resource`.

This function is essentially an `int` cast of `resource` to make it easier to retrieve the resource ID.

# Examples

<div class="example">

<div class="title">

`get_resource_id` produces the same result as an `int` cast

</div>

```
<?php
$handle = fopen("php://stdout", "w");

echo (int) $handle . "\n";

echo get_resource_id($handle);

?>

    
```

```
698
698

    
```

</div>

# See Also

`get_resource_type`
