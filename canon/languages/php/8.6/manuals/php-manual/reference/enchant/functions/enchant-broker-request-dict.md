<!-- Source: PHP Documentation, php/doc-en, reference/enchant/functions/enchant-broker-request-dict.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

enchant_broker_request_dict

Create a new dictionary using a tag

# Description

    EnchantDictionary enchant_broker_request_dict(EnchantBroker $broker, string $tag)

create a new dictionary using tag, the non-empty language tag you wish to request a dictionary for ("en_US", "de_DE", ...)

# Parameters

`tag`  
A tag describing the locale, for example en_US, de_DE

# Return Values

Returns an `EnchantDictionary` instance on success.

# Errors/Exceptions

Throws a ValueError if `tag` is empty.

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | On success, this function returns an `EnchantDictionary` instance now; previously, a `resource` was returned. |

# Examples

<div class="example">

<div class="title">

A `enchant_broker_request_dict` example

</div>

Check if a dictionary exists using `enchant_broker_dict_exists` and request it.

```
<?php
$tag = 'en_US';
$broker = enchant_broker_init();
if (enchant_broker_dict_exists($broker,$tag)) {
    $dict = enchant_broker_request_dict($broker, $tag);
    var_dump($dict);
}
?>

   
```

</div>

# See Also

enchant_dict_describe

enchant_broker_dict_exists

enchant_broker_free_dict
