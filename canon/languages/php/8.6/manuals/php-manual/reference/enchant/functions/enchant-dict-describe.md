<!-- Source: PHP Documentation, php/doc-en, reference/enchant/functions/enchant-dict-describe.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

enchant_dict_describe

Describes an individual dictionary

# Description

    array enchant_dict_describe(EnchantDictionary $dictionary)

Returns the details of the dictionary.

# Parameters

# Return Values

Returns an array describing the dictionary, with the keys `lang`, `name`, `desc` and `file`.

# Errors/Exceptions

# Changelog

| Version | Description                                                      |
|---------|------------------------------------------------------------------|
| 8.0.0   | Prior to this version, the function returned `false` on failure. |

# Examples

<div class="example">

<div class="title">

A `enchant_dict_describe` example

</div>

Check if a dictionary exists using `enchant_broker_dict_exists` and show the detail of it.

```
<?php
$tag = 'en_US';
$broker = enchant_broker_init();
if (enchant_broker_dict_exists($broker, $tag)) {
    $dict = enchant_broker_request_dict($broker, $tag);
    $dict_details = enchant_dict_describe($dict);
    print_r($dict_details);
}
?>

   
```

    Array
    (
        [lang] => en_US
        [name] => aspell
        [desc] => Aspell Provider
        [file] => /usr/lib/enchant/libenchant_aspell.so
    )

       

</div>
