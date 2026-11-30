<!-- Source: PHP Documentation, php/doc-en, reference/info/functions/phpcredits.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

phpcredits

Prints out the credits for PHP

# Description

    true phpcredits([int $flags = CREDITS_ALL])

This function prints out the credits listing the PHP developers, modules, etc. It generates the appropriate HTML codes to insert the information in a page.

# Parameters

`flags`  
To generate a custom credits page, you may want to use the `flags` parameter.

| name | description |
|----|----|
| CREDITS_ALL | All the credits, equivalent to using: `CREDITS_DOCS` + `CREDITS_GENERAL` + `CREDITS_GROUP` + `CREDITS_MODULES` + `CREDITS_FULLPAGE`. It generates a complete stand-alone HTML page with the appropriate tags. |
| CREDITS_DOCS | The credits for the documentation team |
| CREDITS_FULLPAGE | Usually used in combination with the other flags. Indicates that a complete stand-alone HTML page needs to be printed including the information indicated by the other flags. |
| CREDITS_GENERAL | General credits: Language design and concept, PHP authors and SAPI module. |
| CREDITS_GROUP | A list of the core developers |
| CREDITS_MODULES | A list of the extension modules for PHP, and their authors |
| CREDITS_SAPI | A list of the server API modules for PHP, and their authors |

Pre-defined `phpcredits` flags

# Return Values

# Examples

<div class="example">

<div class="title">

Prints the general credits

</div>

```
<?php
phpcredits(CREDITS_GENERAL);
?>

    
```

</div>

<div class="example">

<div class="title">

Prints the core developers and the documentation group

</div>

```
<?php
phpcredits(CREDITS_GROUP | CREDITS_DOCS | CREDITS_FULLPAGE);
?>

    
```

</div>

<div class="example">

<div class="title">

Printing all the credits

</div>

```
<html>
 <head>
  <title>My credits page</title>
 </head>
 <body>
<?php
// some code of your own
phpcredits(CREDITS_ALL - CREDITS_FULLPAGE);
// some more code
?>
 </body>
</html>

    
```

</div>

# Notes

> [!NOTE]
> `phpcredits` outputs plain text instead of HTML when using the CLI mode.

# See Also

`phpversion`, `phpinfo`
