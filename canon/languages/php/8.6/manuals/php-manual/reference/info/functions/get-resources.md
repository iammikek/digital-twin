<!-- Source: PHP Documentation, php/doc-en, reference/info/functions/get-resources.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

get_resources

Returns active resources

# Description

    array get_resources([string $type = null])

Returns an array of all currently active `resource`s, optionally filtered by resource type.

> [!NOTE]
> This function is meant for debugging and testing purposes. It is not supposed to be used in production environments, especially not to access or even manipulate resources which are normally not accessible (e.g. the underlying stream resource of `SplFileObject` instances).

# Parameters

`type`  
If defined, this will cause `get_resources` to only return resources of the given type. [A list of resource types is available.](#resource)

If the `string` `Unknown` is provided as the type, then only resources that are of an unknown type will be returned.

If omitted, all resources will be returned.

# Return Values

Returns an `array` of currently active resources, indexed by resource number.

# Changelog

| Version | Description             |
|---------|-------------------------|
| 8.0.0   | `type` is nullable now. |

# Examples

<div class="example">

<div class="title">

Unfiltered `get_resources`

</div>

```
<?php
$fp = tmpfile();
var_dump(get_resources());
?>

    
```

    array(1) {
      [1]=>
      resource(1) of type (stream)
    }

        

</div>

<div class="example">

<div class="title">

Filtered `get_resources`

</div>

```
<?php
$fp = tmpfile();
var_dump(get_resources('stream'));
var_dump(get_resources('curl'));
?>

    
```

    array(1) {
      [1]=>
      resource(1) of type (stream)
    }
    array(0) {
    }

        

</div>

# See Also

`get_loaded_extensions`, `get_defined_constants`, `get_defined_functions`, `get_defined_vars`
