<!-- Source: PHP Documentation, php/doc-en, reference/libxml/functions/libxml-use-internal-errors.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

libxml_use_internal_errors

Disable libxml errors and allow user to fetch error information as needed

# Description

    bool libxml_use_internal_errors([bool $use_errors = null])

`libxml_use_internal_errors` allows you to disable standard libxml errors and enable user error handling.

# Parameters

`use_errors`  
Enable (`true`) user error handling or disable (`false`) user error handling. Disabling will also clear any existing libxml errors.

# Return Values

This function returns the previous value of `use_errors`.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | `use_errors` is nullable now. Previously, its default was `false`. |

# Examples

<div class="example">

<div class="title">

A `libxml_use_internal_errors` example

</div>

This example demonstrates the basic usage of libxml errors and the value returned by this function.

```
<?php

// enable user error handling
var_dump(libxml_use_internal_errors(true));

// load the document
$doc = new DOMDocument;

if (!$doc->load('file.xml')) {
    foreach (libxml_get_errors() as $error) {
        // handle errors here
    }

    libxml_clear_errors();
}

?>

    
```

    bool(false)

        

</div>

# See Also

`libxml_clear_errors`, `libxml_get_errors`
