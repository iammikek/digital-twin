<!-- Source: PHP Documentation, php/doc-en, reference/gettext/functions/bindtextdomain.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

bindtextdomain

Sets or gets the path for a domain

# Description

    string bindtextdomain(string $domain, [string $directory = null])

The `bindtextdomain` function sets or gets the path for a domain.

# Parameters

`domain`  
The domain.

`directory`  
The directory path. An empty `string` or `"0"` means the current directory. If `null`, the currently set directory is returned.

# Return Values

The full pathname for the `domain` currently being set, . `false` is also returned if `directory` does not exist.

# Errors/Exceptions

Throws a ValueError if `domain` is the empty `string` or longer than 1024 bytes.

Throws a ValueError if `domain` or `directory` contains null bytes.

# Changelog

| Version | Description |
|----|----|
| 8.4.4 | Now throws a ValueError if `domain` or `directory` contains null bytes. |
| 8.4.0 | `directory` is optional now. Previously, the parameter always had to be specified. |
| 8.0.3 | `directory` is nullable now. Previously, it was not possible to retrieve the currently set directory. |
| 8.0.0 | Now throws a ValueError if `domain` is the empty `string` or too long. Previously, an `E_WARNING` was raised and `false` was returned. |

# Examples

<div class="example">

<div class="title">

`bindtextdomain` example

</div>

```
<?php

$domain = 'myapp';
echo bindtextdomain($domain, '/usr/share/myapp/locale');

?>

    
```

    /usr/share/myapp/locale

        

</div>

# Notes

> [!NOTE]
> The `bindtextdomain` information is maintained per process, not per thread.
