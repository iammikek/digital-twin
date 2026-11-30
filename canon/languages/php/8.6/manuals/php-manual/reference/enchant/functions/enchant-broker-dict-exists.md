<!-- Source: PHP Documentation, php/doc-en, reference/enchant/functions/enchant-broker-dict-exists.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

enchant_broker_dict_exists

Whether a dictionary exists or not

# Description

    bool enchant_broker_dict_exists(EnchantBroker $broker, string $tag)

Tells if a dictionary exists or not, using a non-empty tags

# Parameters

`tag`  
non-empty tag in the LOCALE format, ex: us_US, ch_DE, etc.

# Return Values

Returns `true` when the tag exist or `false` when not.

# Errors/Exceptions

Throws a ValueError if `tag` is empty.

# Changelog

| Version | Description                                |
|---------|--------------------------------------------|
| 8.5.0   | Now throws a ValueError if `tag` is empty. |

# Examples

<div class="example">

<div class="title">

A `enchant_broker_dict_exists` example

</div>

```
<?php
$tag = 'en_US';
$r = enchant_broker_init();
if (enchant_broker_dict_exists($r,$tag)) {
    echo $tag . " dictionary found.\n";
}
?>

   
```

</div>

# See Also

enchant_broker_describe
