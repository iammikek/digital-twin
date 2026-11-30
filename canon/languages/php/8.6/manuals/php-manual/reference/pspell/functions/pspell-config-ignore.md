<!-- Source: PHP Documentation, php/doc-en, reference/pspell/functions/pspell-config-ignore.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pspell_config_ignore

Ignore words less than N characters long

# Description

    bool pspell_config_ignore(PSpell\Config $config, int $min_length)

`pspell_config_ignore` should be used on a config before calling `pspell_new_config`. This function allows short words to be skipped by the spell checker.

# Parameters

`config`  

`min_length`  
Words less than `min_length` characters will be skipped.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pspell_config_ignore`

</div>

```
<?php
$pspell_config = pspell_config_create("en");
pspell_config_ignore($pspell_config, 5);
$pspell = pspell_new_config($pspell_config);
pspell_check($pspell, "abcd");    //will not result in an error
?>

    
```

</div>
