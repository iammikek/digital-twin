<!-- Source: PHP Documentation, php/doc-en, reference/network/functions/header-remove.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

header_remove

Remove previously set headers

# Description

    void header_remove([string $name = null])

Removes an HTTP header previously set using `header`.

# Parameters

`name`  
The header name to be removed. When `null`, all previously set headers are removed.

> [!NOTE]
> This parameter is case-insensitive.

# Return Values

# Changelog

| Version | Description             |
|---------|-------------------------|
| 8.0.0   | `name` is nullable now. |

# Examples

<div class="example">

<div class="title">

Unsetting specific header.

</div>

```
<?php
header("X-Foo: Bar");
header("X-Bar: Baz");
header_remove("X-Foo"); 
?>

    
```

    X-Bar: Baz

        

</div>

<div class="example">

<div class="title">

Unsetting all previously set headers.

</div>

```
<?php
header("X-Foo: Bar");
header("X-Bar: Baz");
header_remove(); 
?>

    
```

        

</div>

# Notes

> [!CAUTION]
> This function will remove *all* headers set by PHP, including cookies, session and the `X-Powered-By` headers.

# See Also

`header`, `headers_sent`, `header_register_callback`
