<!-- Source: PHP Documentation, php/doc-en, reference/var/functions/get-resource-type.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

get_resource_type

Returns the resource type

# Description

    string get_resource_type(resource $resource)

This function gets the type of the given resource.

# Parameters

`resource`  
The evaluated resource handle.

# Return Values

If the given `resource` is a resource, this function will return a string representing its type. If the type is not identified by this function, the return value will be the string `Unknown`.

This function will return `null` and generate an error if `resource` is not a `resource`.

# Examples

<div class="example">

<div class="title">

`get_resource_type` example

</div>

```
<?php
$fp = fopen("foo", "w");
echo get_resource_type($fp) . "\n";
?>

    
```

```
stream

    
```

</div>

# See Also

`get_resource_id`
