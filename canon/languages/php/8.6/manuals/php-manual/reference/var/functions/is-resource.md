<!-- Source: PHP Documentation, php/doc-en, reference/var/functions/is-resource.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

is_resource

Finds whether a variable is a resource

# Description

    bool is_resource(mixed $value)

Finds whether the given variable is a `resource`.

# Parameters

`value`  
The variable being evaluated.

# Return Values

Returns `true` if `value` is a `resource`, `false` otherwise.

# Examples

<div class="example">

<div class="title">

`is_resource` example

</div>

```
<?php

$handle = fopen("php://stdout", "w");
if (is_resource($handle)) {
    echo '$handle is a resource';
}

?>

    
```

```
$handle is a resource

    
```

</div>

# Notes

> [!NOTE]
> `is_resource` is not a strict type-checking method: it will return `false` if `value` is a resource variable that has been closed.

# See Also

[The resource-type documentation](#language.types.resource), `get_resource_type`
