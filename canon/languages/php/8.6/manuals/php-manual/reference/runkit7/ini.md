<!-- Source: PHP Documentation, php/doc-en, reference/runkit7/ini.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Runtime Configuration

| Name | Default | Changeable | Changelog |
|----|----|----|----|
| [runkit.superglobal](#ini.runkit7.superglobal) | "" | `INI_PERDIR` |  |
| [runkit.internal_override](#ini.runkit7.internal-override) | "0" | `INI_SYSTEM` |  |

Runkit Configuration Options

`runkit.superglobal` `string`  
Comma-separated list of variable names to be treated as superglobals. This value should be set in the systemwide php.ini file, but may work in perdir configuration contexts depending on your SAPI.

<div class="example">

<div class="title">

Custom Superglobals with runkit.superglobal=\_FOO,\_BAR in php.ini

</div>

```
      
<?php
function show_values() {
  echo "Foo is $_FOO\n";
  echo "Bar is $_BAR\n";
  echo "Baz is $_BAZ\n";
}

$_FOO = 'foo';
$_BAR = 'bar';
$_BAZ = 'baz';

/* Displays foo and bar, but not baz */
show_values();
?>

     
```

</div>

`runkit.internal_override` `bool`  
Enables ability to modify/rename/remove internal functions.
