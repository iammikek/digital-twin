<!-- Source: PHP Documentation, php/doc-en, reference/pspell/functions/pspell-config-runtogether.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

pspell_config_runtogether

Consider run-together words as valid compounds

# Description

    bool pspell_config_runtogether(PSpell\Config $config, bool $allow)

This function determines whether run-together words will be treated as legal compounds. That is, "thecat" will be a legal compound, although there should be a space between the two words. Changing this setting only affects the results returned by `pspell_check`; `pspell_suggest` will still return suggestions.

`pspell_config_runtogether` should be used on a config before calling `pspell_new_config`.

# Parameters

`config`  

`allow`  
`true` if run-together words should be treated as legal compounds, `false` otherwise.

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div class="example">

<div class="title">

`pspell_config_runtogether`

</div>

```
<?php
$pspell_config = pspell_config_create("en");
pspell_config_runtogether($pspell_config, true);
$pspell = pspell_new_config($pspell_config);
pspell_check($pspell, "thecat");
?>

    
```

</div>
